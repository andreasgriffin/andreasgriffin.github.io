#!/usr/bin/env python3
"""Exercise the built-site link checker, including its failure behavior."""

import subprocess
import sys
import tempfile
from pathlib import Path

checker = Path('scripts/check_internal_links.py').resolve()
with tempfile.TemporaryDirectory(prefix='internal-links-') as temp:
    root = Path(temp)
    site = root / 'site'
    (site / 'en' / 'next').mkdir(parents=True)
    (site / 'en' / 'next' / 'index.html').write_text('<h1 id="section">Next</h1>', encoding='utf-8')
    (site / 'image.png').write_bytes(b'image')
    (site / 'en' / 'index.html').write_text('''
        <a href="next/#section">valid</a>
        <a href="https://bitcoin-safe.org/en/next/?q=1#section">absolute</a>
        <a href="https://example.com/missing">external</a>
        <img src="/image.png">
        <a href="/missing/">broken page</a>
        <a href="next/#missing">broken anchor</a>
        <img src="/missing.png">
    ''', encoding='utf-8')
    command = [sys.executable, str(checker), str(site)]
    result = subprocess.run(command, text=True, capture_output=True)
    assert result.returncode == 1, result.stdout + result.stderr
    for target in ('/missing/', '/en/next/#missing', '/missing.png'):
        assert target in result.stderr, result.stderr
    (site / 'missing').mkdir()
    (site / 'missing' / 'index.html').write_text('', encoding='utf-8')
    (site / 'missing.png').write_bytes(b'image')
    (site / 'en' / 'next' / 'index.html').write_text('<h1 id="section">Next</h1><div id="missing"></div>', encoding='utf-8')
    result = subprocess.run(command, text=True, capture_output=True)
    assert result.returncode == 0, result.stdout + result.stderr
print('Internal link checker tests passed')
