#!/usr/bin/env python3
"""Check the generated SEO metadata and heading hierarchy on representative pages."""
import argparse
import json
from html.parser import HTMLParser
from pathlib import Path


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.meta = {}
        self.headings = []
        self.links = []
        self.jsonld = []
        self._script = None
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == 'meta':
            key = values.get('name') or values.get('property')
            if key:
                self.meta[key] = values.get('content', '')
        if tag in ('h1', 'h2', 'h3'):
            self.headings.append((tag, values.get('id'), values.get('class', '')))
        if tag == 'a' and values.get('href'):
            self.links.append(values['href'])
        if tag == 'script' and values.get('type') == 'application/ld+json':
            self._script = []

    def handle_data(self, data):
        if self._script is not None:
            self._script.append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self._script is not None:
            self.jsonld.append(json.loads(''.join(self._script)))
            self._script = None


def read(root, path):
    return Page(root / path / 'index.html')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build-dir', default='public')
    root = Path(parser.parse_args().build_dir)
    samples = {
        'de/library/supported-hardware-signers/coldcard-q': 'Bitcoin-Only-Signer',
        'fr/library/supported-hardware-signers/trezor': 'écran tactile',
        'es/library/supported-hardware-signers/trezor': 'pantalla táctil',
        'de/library/supported-hardware-signers/jade': 'Kamera und Akku',
    }
    for path, phrase in samples.items():
        page = read(root, path)
        description = page.meta['description']
        assert phrase in description, path
        assert page.meta['og:description'] == description, path
        assert page.meta['twitter:description'] == description, path
        article = next(x for x in page.jsonld if x.get('@type') == 'Article')
        assert article['mainEntityOfPage'] == 'https://bitcoin-safe.org/' + path + '/', path
        assert article['description'] == description, path
        assert 'datePublished' not in article and 'dateModified' not in article, path
        assert sum(h[0] == 'h1' for h in page.headings) == 1, path
        assert any(h[0] == 'h2' and h[1] == 'videos' and 'h1' in h[2].split()
                   for h in page.headings), path
    explicit = read(root, 'ca/library/supported-hardware-signers/trezor')
    assert explicit.meta['description'].startswith('Utilitza Trezor Safe 3 i 5 amb Bitcoin-Safe.')
    for path, style in [
        ('ru/library/verify-receive-address', 'h3'),
        ('ja/library/send-bitcoin', 'h3'),
        ('en/library/compact-block-filters', 'h2'),
        ('en/library/tor-config', 'h3'),
    ]:
        page = read(root, path)
        assert sum(h[0] == 'h1' for h in page.headings) == 1, path
        assert style in next(h[2].split() for h in page.headings if h[0] == 'h1'), path
    home = read(root, 'de')
    assert 'kostenlose Open-Source-Desktop-Wallet' in home.meta['description']
    jade = read(root, 'de/library/supported-hardware-signers/jade')
    jade_plus = read(root, 'de/library/supported-hardware-signers/jade-plus')
    assert 'https://bitcoin-safe.org/de/library/supported-hardware-signers/jade-plus/' in jade.links
    assert 'https://bitcoin-safe.org/de/library/supported-hardware-signers/jade/' in jade_plus.links
    news = read(root, 'en/news/coldcard-insecure-seed')
    article = next(x for x in news.jsonld if x.get('@type') == 'Article')
    assert article['datePublished'].startswith('2026-08-02')
    print('Localized signer metadata, explicit descriptions, and heading hierarchy verified.')


if __name__ == '__main__':
    main()
