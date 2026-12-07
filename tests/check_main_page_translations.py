#!/usr/bin/env python3
"""Keep the top-level pages available in every configured language."""

import csv
import io
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import urlparse

languages = tomllib.loads(Path('config/_default/languages.toml').read_text())
rows = {
    row['path']: row
    for row in csv.DictReader(io.StringIO(subprocess.check_output(['hugo', 'list', 'all'], text=True)))
}
errors = []
for source in sorted(Path('content').glob('*/*.md')):
    if source.name not in ('index.md', '_index.md'):
        continue
    for lang in languages:
        translated = source if lang == 'en' else source.with_name(f'{source.stem}.{lang}.md')
        if not translated.exists():
            errors.append(f'{translated}: missing translation')
            continue
        if source.parent.name == "library":
            continue  # The library section is deliberately not rendered.
        row = rows.get(str(translated))
        if not row or not urlparse(row['permalink']).path.startswith(f'/{lang}/'):
            errors.append(f'{translated}: Hugo did not assign the expected language')

for lang in languages:
    if not Path(f'config/_default/menus/menus.{lang}.toml').exists():
        errors.append(f'{lang}: missing translated navigation menu')

if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print('Main pages, languages, and navigation verified.')
