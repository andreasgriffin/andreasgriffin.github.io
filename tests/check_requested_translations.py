#!/usr/bin/env python3
"""Check translated pages and their historical URLs in the Hugo output."""
from pathlib import Path
import re
import sys

new_languages = ('bn', 'pt-br', 'sv', 'ta', 'vi')
all_languages = ('ar', 'bn', 'ca', 'de', 'es', 'fa', 'fr', 'hi', 'id', 'it',
                 'ja', 'ko', 'my', 'pl', 'pt', 'pt-br', 'ru', 'sv', 'ta',
                 'th', 'tr', 'uk', 'vi', 'zh')
routes = {
    'knowledge/compact-block-filters': ('library/compact-block-filters', new_languages),
    'knowledge/tor-config': ('library/tor-config', new_languages),
    'knowledge/instant-transactions-notifications': ('library/instant-transactions-notifications', all_languages),
    'knowledge/supported-hardware-signers': ('library/supported-hardware-signers', new_languages),
    'features/collaboration': ('library/collaboration', new_languages),
    'features/label-sync': ('library/label-sync', new_languages),
}
for slug in ('bitbox02', 'coldcard-q', 'jade', 'jade-plus', 'keystone', 'krux',
             'ledger', 'jade-core', 'passport-prime', 'seedsigner', 'specter', 'trezor'):
    routes[f'knowledge/supported-hardware-signers/{slug}'] = (f'library/supported-hardware-signers/{slug}', new_languages)
routes['knowledge/supported-hardware-signers/keycard-shell'] = ('library/supported-hardware-signers/keycard-shell', ('en',) + all_languages)
for slug in ('library/supported-hardware-signers/metrovault', 'news/coldcard-insecure-seed'):
    routes[slug] = (slug, ('bn', 'sv', 'ta', 'vi'))

errors = []
for route, (canonical, languages) in routes.items():
    for language in languages:
        for path in {route, canonical}:
            page = Path('public') / language / path / 'index.html'
            if not page.exists():
                errors.append(f'{page}: missing')
                continue
            html = page.read_text()
            if path != canonical:
                expected = f'/{language}/{canonical}/'
                if not re.search(
                    r'<link rel=(?:["\']canonical["\']|canonical)\s+'
                    r'href=(?:["\'][^"\']*|https?://[^>]*?)'
                    + re.escape(expected.rstrip('/'))
                    + r'/?(?:["\']|>)',
                    html,
                ):
                    errors.append(f'{page}: redirect does not target {expected}')
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print('Requested translated pages and legacy URLs verified.')
