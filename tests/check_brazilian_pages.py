#!/usr/bin/env python3
"""Ensure each published English content page has a rendered pt-br counterpart."""

import csv
import io
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

rows = list(csv.DictReader(io.StringIO(subprocess.check_output(['hugo', 'list', 'all'], text=True))))
future = {row['path'] for row in csv.DictReader(io.StringIO(subprocess.check_output(['hugo', 'list', 'future'], text=True)))}
by_path = {row['path']: row for row in rows}
errors = []
checked = 0
for row in rows:
    source = Path(row['path'])
    if source.suffix != '.md' or source.name.count('.') != 1:
        continue
    if row['draft'].lower() == 'true':
        continue
    translated = source.with_name(f'{source.stem}.pt-br.md')
    target = by_path.get(str(translated))
    if not target or target['draft'].lower() == 'true':
        errors.append(f'{source}: published pt-br page missing')
        continue
    if str(translated) in future:
        if str(source) not in future:
            errors.append(f'{translated}: translation is scheduled after the English page')
            continue
    permalink = urlsplit(target['permalink']).path
    if not permalink.startswith('/pt-br/'):
        errors.append(f'{translated}: unexpected permalink {permalink}')
        continue
    if str(source) in future:
        checked += 1
        continue
    output = Path('public') / unquote(permalink).lstrip('/') / 'index.html'
    if not output.exists():
        errors.append(f'{translated}: rendered page missing at {output}')
    checked += 1

if not checked:
    errors.append('No English content pages were found to check')

# The security notice and setup guide must include the important current guidance
# and use the media from the original English page bundle.
for file, snippets in {
    'public/pt-br/library/supported-hardware-signers/metrovault/index.html': ['NÃO O USE', 'não é tão alta'],
    'public/pt-br/library/setup-singlesig-wallet/index.html': ['sped-up%20wizard%20cropped.mp4'],
    'public/pt-br/news/coldcard-insecure-seed/index.html': ['MARA Slipstream'],
}.items():
    page = Path(file)
    if not page.exists():
        errors.append(f'{file}: rendered page missing')
        continue
    text = page.read_text()
    for snippet in snippets:
        if snippet not in text:
            errors.append(f'{file}: missing expected content {snippet!r}')

if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print(f'Brazilian Portuguese translations and rendered output verified for {checked} pages.')
