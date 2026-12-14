#!/usr/bin/env python3
"""Verify dedicated watch pages and the supporting tutorial links in a Hugo build."""
import argparse
import json
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree

BASE = 'https://bitcoin-safe.org/'
VIDEOS = {
    'en/watch/multisig-setup/': ('OSAmVnqenso', 'en/library/setup-multisig-wallet/'),
    'en/watch/verify-receive-address/': ('dbSmQmt0uDI', 'en/library/verify-receive-address/'),
    'en/watch/collaborative-multisig-signing/': ('oQB2qzYZ_cw', 'en/library/collaboration/'),
    'en/watch/jade-plus-address-verification/': ('h5FkOYj9OT8', 'en/library/supported-hardware-signers/jade/'),
    'en/watch/bitcoin-safe-1-8-0/': ('S0O40-p_w0M', 'en/news/bitcoin-safe-1-8-0/'),
    'zh/watch/singlesig-tutorial/': ('4hbLU2Pv6lY', 'zh/library/setup-singlesig-wallet/'),
}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.iframes = []
        self.all_iframes = []
        self.links = []
        self.meta = []
        self.schema = []
        self.in_main = False
        self.in_script = False
        self.chunks = []
        self.h1 = 0
        self.feed(path.read_text(encoding='utf-8'))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'main':
            self.in_main = True
        if tag == 'iframe':
            self.all_iframes.append(attrs)
            if self.in_main:
                self.iframes.append(attrs)
        if tag == 'h1' and self.in_main:
            self.h1 += 1
        if tag == 'a' and attrs.get('href'):
            self.links.append(attrs['href'])
        if tag in ('meta', 'link'):
            self.meta.append(attrs)
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.in_script = True
            self.chunks = []

    def handle_data(self, data):
        if self.in_script:
            self.chunks.append(data)

    def handle_endtag(self, tag):
        if tag == 'main':
            self.in_main = False
        if tag == 'script' and self.in_script:
            self.schema.append(json.loads(''.join(self.chunks)))
            self.in_script = False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build-dir', default='public')
    root = Path(parser.parse_args().build_dir)
    sitemap = set()
    for file in root.glob('*/sitemap.xml'):
        sitemap.update(x.text for x in ElementTree.parse(file).findall('.//{*}url/{*}loc'))
    for path, (video_id, guide) in VIDEOS.items():
        page = Page(root / path / 'index.html')
        guide_page = Page(root / guide / 'index.html')
        video_url = 'https://www.youtube-nocookie.com/embed/' + video_id
        thumb = 'https://i.ytimg.com/vi/' + video_id + '/hqdefault.jpg'
        assert page.h1 == 1 and len(page.iframes) == 1, path
        assert page.iframes[0].get('src') == video_url, path
        assert page.iframes[0].get('loading') != 'lazy', path
        assert any(x.get('rel') == 'canonical' and x.get('href') == BASE + path for x in page.meta), path
        assert not any(x.get('name') == 'robots' and 'noindex' in x.get('content', '').lower() for x in page.meta), path
        assert BASE + path in sitemap, path
        assert BASE + guide in page.links and BASE + path in guide_page.links, path
        index = Page(root / path.split('/')[0] / 'watch/index.html')
        assert index.h1 == 1 and not index.all_iframes, path
        assert '/' + path in index.links, path
        assert len(page.schema) == 1 and page.schema[0].get('@type') == 'VideoObject', path
        schema = page.schema[0]
        assert schema['embedUrl'] == video_url and schema['mainEntityOfPage'] == BASE + path, path
        assert schema['thumbnailUrl'] == [thumb] and schema['name'] and schema['description'], path
        assert datetime.fromisoformat(schema['uploadDate']).tzinfo is not None, path
        assert 'contentUrl' not in schema, path
        assert any(x.get('property') == 'og:video' and x.get('content') == video_url for x in page.meta), path
        assert any(x.get('name') == 'twitter:image' and x.get('content') == thumb for x in page.meta), path
    tutorial = Page(root / 'en/library/verify-receive-address/index.html')
    assert not any(x.get('@type') == 'VideoObject' for x in tutorial.schema)
    assert tutorial.all_iframes, 'The supplementary video should still render on the tutorial.'
    print(f'{len(VIDEOS)} watch pages, video metadata, sitemaps, and guide links verified.')


if __name__ == '__main__':
    main()
