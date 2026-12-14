#!/usr/bin/env python3
"""Fetch read-only Search Console data for the configured Hugo site."""
import argparse
import json
import os
import sys
import tempfile
import tomllib
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

from google.auth.exceptions import GoogleAuthError
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google.oauth2 import service_account
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPE = 'https://www.googleapis.com/auth/webmasters.readonly'
PAGE_SIZE = 25000
ROOT = Path(__file__).resolve().parent.parent


def outside_repository(path):
    return not Path(path).expanduser().resolve().is_relative_to(ROOT.resolve())


def oauth_credentials(client_path, token_path):
    client = Path(client_path).expanduser().resolve()
    token = Path(token_path).expanduser().resolve()
    if not outside_repository(client) or not outside_repository(token):
        raise ValueError('OAuth client and token files must be outside the repository')
    credentials = Credentials.from_authorized_user_file(str(token), [SCOPE]) if token.exists() else None
    if credentials and credentials.expired and credentials.refresh_token:
        credentials.refresh(Request())
    if not credentials or not credentials.valid:
        flow = InstalledAppFlow.from_client_secrets_file(str(client), scopes=[SCOPE],
                                                          autogenerate_code_verifier=True)
        print('Opening your browser for read-only Google Search Console authorization. Complete the Google consent screen.', flush=True)
        credentials = flow.run_local_server(host='localhost', port=0, open_browser=True,
                                            authorization_prompt_message=None,
                                            success_message='Authorization completed. You may close this tab.',
                                            timeout_seconds=600)
    token.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix='.oauth-token-', dir=token.parent)
    try:
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            f.write(credentials.to_json())
        os.replace(temporary, token)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)
    return credentials


def matching_property(property_url, base_url):
    base = urlsplit(base_url)
    if property_url.startswith('sc-domain:'):
        domain = property_url[len('sc-domain:'):].lower().rstrip('.')
        host = (base.hostname or '').lower().rstrip('.')
        return host == domain or host.endswith('.' + domain)
    prop = urlsplit(property_url)
    path = prop.path or '/'
    return (prop.scheme.lower() == base.scheme.lower()
            and prop.netloc.lower() == base.netloc.lower()
            and (base.path or '/').startswith(path))


def fetch(service, property_url, start, end, dimensions):
    rows = []
    offset = 0
    while True:
        body = {'startDate': str(start), 'endDate': str(end), 'type': 'web',
                'dimensions': dimensions, 'rowLimit': PAGE_SIZE, 'startRow': offset,
                'dataState': 'final'}
        batch = service.searchanalytics().query(siteUrl=property_url, body=body).execute().get('rows', [])
        rows.extend(batch)
        if len(batch) < PAGE_SIZE:
            break
        offset += len(batch)
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    auth = parser.add_mutually_exclusive_group()
    auth.add_argument('--credentials', default=None,
                        help='Path to a local service account key; alternatively set GOOGLE_APPLICATION_CREDENTIALS')
    auth.add_argument('--oauth-client', help='Path to an OAuth Desktop client JSON file outside the repository')
    parser.add_argument('--oauth-token', default='~/.config/hugo-seo/search-console-token.json',
                        help='OAuth token file outside the repository')
    parser.add_argument('--property', help='Exact Search Console property, required if multiple match')
    parser.add_argument('--end-date', help='Last day of the current period (YYYY-MM-DD); default is three days before today in Pacific time')
    parser.add_argument('--output', default='.gsc-data/search-performance.json', help='Local output file (contains search performance data)')
    args = parser.parse_args()
    service_account_path = args.credentials or (None if args.oauth_client else os.environ.get('GOOGLE_APPLICATION_CREDENTIALS'))
    if not service_account_path and not args.oauth_client:
        parser.error('Provide --oauth-client, --credentials, or set GOOGLE_APPLICATION_CREDENTIALS.')
    with (ROOT / 'config/_default/config.toml').open('rb') as f:
        base_url = tomllib.load(f)['baseURL']
    try:
        credentials = (oauth_credentials(args.oauth_client, args.oauth_token) if args.oauth_client else
                       service_account.Credentials.from_service_account_file(service_account_path, scopes=[SCOPE]))
        service = build('searchconsole', 'v1', credentials=credentials, cache_discovery=False)
        properties = service.sites().list().execute().get('siteEntry', [])
        matches = [p['siteUrl'] for p in properties if matching_property(p['siteUrl'], base_url)
                   and p.get('permissionLevel') != 'siteUnverifiedUser']
        if args.property:
            if args.property not in matches:
                print('The selected property is not an accessible match for the configured base URL.', file=sys.stderr)
                return 1
            selected = args.property
        elif len(matches) == 1:
            selected = matches[0]
        else:
            print(f'Found {len(matches)} accessible matching properties for {base_url}.', file=sys.stderr)
            for prop in matches:
                print(f'  {prop}', file=sys.stderr)
            print('Grant Search Console access if none match; use --property to choose if more than one matches.', file=sys.stderr)
            return 1
        end = datetime.strptime(args.end_date, '%Y-%m-%d').date() if args.end_date else datetime.now(ZoneInfo('America/Los_Angeles')).date() - timedelta(days=3)
        periods = {'current': (end - timedelta(days=89), end),
                   'previous': (end - timedelta(days=179), end - timedelta(days=90))}
        result = {'property': selected, 'base_url': base_url, 'search_type': 'web', 'periods': {}}
        for label, (start, finish) in periods.items():
            data = {'start': str(start), 'end': str(finish)}
            for name, dims in [('totals', []), ('pages', ['page']), ('queries', ['query']), ('page_queries', ['page', 'query'])]:
                data[name] = fetch(service, selected, start, finish, dims)
            result['periods'][label] = data
        if not result['periods']['current']['totals']:
            print('The current period returned no performance rows. Check property access, dates, and data availability.', file=sys.stderr)
            return 1
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f'Fetched search performance for {selected}; saved to {output}.')
        print('Rows may be limited or anonymized by Search Console; page/query breakdowns may not sum to totals.')
        return 0
    except HttpError as exc:
        print(f'Search Console API request failed (HTTP {exc.resp.status}). Check API enablement and property access.', file=sys.stderr)
    except (GoogleAuthError, OSError, ValueError) as exc:
        print(f'Authentication, date, or file operation failed ({type(exc).__name__}); check the local credentials path and account setup.', file=sys.stderr)
    except Exception as exc:
        # OAuth errors can contain sensitive response details; never print them.
        print(f'Search Console connection failed ({type(exc).__name__}); check browser authorization and connectivity.', file=sys.stderr)
    return 1


if __name__ == '__main__':
    sys.exit(main())
