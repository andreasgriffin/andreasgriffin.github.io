#!/usr/bin/env python3
"""Check the rendered signer catalog and retired Passport Core redirects."""
from html.parser import HTMLParser
from pathlib import Path


class CatalogParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cards = []
        self.chips = []
        self.price = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = attrs.get('class', '').split()
        if 'data-hardware-signer-card' in attrs:
            self.cards.append(attrs)
        if 'hardware-signer-price' in classes:
            assert tag == 'span' and 'feature-chip' in classes
            self.price = []
            self.chips.append(self.price)

    def handle_data(self, data):
        if self.price is not None:
            self.price.append(data)

    def handle_endtag(self, tag):
        if tag == 'span' and self.price is not None:
            self.price = None


for language in ('en', 'de', 'fr', 'pt-br', 'zh'):
    root = Path('public') / language
    overview = (root / 'library/supported-hardware-signers/index.html').read_text()
    assert 'Passport Core' not in overview
    catalog = CatalogParser()
    catalog.feed(overview)
    jade = next(card for card in catalog.cards if card['data-sort-name'] == 'jade core')
    assert jade['data-sort-price'] == '99'
    assert set(jade['data-connection-types'].split(',')) == {'usb', 'bluetooth'}
    assert len(catalog.cards) == len(catalog.chips)
    assert any('99' in ''.join(chip) and '≈' in ''.join(chip) for chip in catalog.chips)
    detail = (root / 'library/supported-hardware-signers/jade-core/index.html').read_text()
    assert 'hardware-signer-price feature-chip' in detail and '99 USD' in detail
    for old_path in ('library', 'knowledge'):
        redirect = (root / old_path / 'supported-hardware-signers/passport/index.html').read_text()
        assert f'/{language}/library/supported-hardware-signers/' in redirect

print('Signer catalog, price chips, Jade Core, and retired page redirects verified.')
