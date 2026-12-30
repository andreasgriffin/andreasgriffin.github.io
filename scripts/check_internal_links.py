#!/usr/bin/env python3
"""Check internal links and media in a built Hugo site."""

import argparse
import posixpath
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id'):
            self.ids.add(attrs['id'])
        if tag == 'a' and attrs.get('name'):
            self.ids.add(attrs['name'])
        for attr in ('href', 'src', 'poster'):
            if attrs.get(attr):
                self.links.append(attrs[attr])

    handle_startendtag = handle_starttag


def check_site(root):
    root = root.resolve()
    pages = {}
    for path in root.rglob('*.html'):
        page = Page()
        page.feed(path.read_text(encoding='utf-8'))
        pages['/' + path.relative_to(root).as_posix()] = page

    if not pages:
        raise ValueError(f'No HTML files found in {root}')

    files = {'/' + p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
    errors = set()
    for source, page in pages.items():
        source_url = 'https://bitcoin-safe.org' + (source[:-10] if source.endswith('/index.html') else source)
        for link in page.links:
            parsed = urlsplit(urljoin(source_url, link))
            host = (parsed.hostname or '').lower()
            if parsed.scheme not in ('http', 'https') or not (host in ('bitcoin-safe.org', 'www.bitcoin-safe.org') or host.endswith('.bitcoin-safe-preview.pages.dev')):
                continue
            path = posixpath.normpath(unquote(parsed.path or '/'))
            if path != '/' and parsed.path.endswith('/'):
                path += '/'
            target = path + 'index.html' if path.endswith('/') else path
            if target not in files and target + '/index.html' in files:
                target += '/index.html'
            fragment = unquote(parsed.fragment).split(':~:text=', 1)[0]
            if target not in files or (fragment and target in pages and fragment not in pages[target].ids):
                errors.add((source, parsed.path + ('#' + parsed.fragment if parsed.fragment else '')))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site', nargs='?', default='public')
    args = parser.parse_args()
    errors = check_site(Path(args.site))
    for source, target in sorted(errors):
        print(f'{source}: {target}', file=sys.stderr)
    print(f'Checked internal links: {len(errors)} broken links')
    if errors:
        sys.exit(1)


if __name__ == '__main__':
    main()
