#!/usr/bin/env python3
"""Verify dedicated watch pages and the supporting tutorial links in a Hugo build."""
import argparse
import json
import tomllib
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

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
        self.main_text = []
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
        elif self.in_main:
            self.main_text.append(data)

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
    home = Page(root / 'en/index.html')
    canonical = next(x['href'] for x in home.meta if x.get('rel') == 'canonical')
    assert canonical.endswith('/en/'), canonical
    base = canonical[:-len('en/')]
    prefix = urlsplit(base).path.rstrip('/')
    sitemap = set()
    alternate_links = set()
    for file in root.glob('*/sitemap.xml'):
        tree = ElementTree.parse(file)
        sitemap.update(x.text for x in tree.findall('.//{*}url/{*}loc'))
        alternate_links.update(x.get('href') for x in tree.findall('.//{http://www.w3.org/1999/xhtml}link'))
    for path, (video_id, guide) in VIDEOS.items():
        page = Page(root / path / 'index.html')
        guide_page = Page(root / guide / 'index.html')
        video_url = 'https://www.youtube-nocookie.com/embed/' + video_id
        thumb = 'https://i.ytimg.com/vi/' + video_id + '/hqdefault.jpg'
        assert page.h1 == 1 and len(page.iframes) == 1, path
        assert page.iframes[0].get('src') == video_url, path
        assert page.iframes[0].get('loading') != 'lazy', path
        assert any(x.get('rel') == 'canonical' and x.get('href') == base + path for x in page.meta), path
        assert not any(x.get('name') == 'robots' and 'noindex' in x.get('content', '').lower() for x in page.meta), path
        assert base + path in sitemap, path
        assert base + guide in page.links and base + path in guide_page.links, path
        index = Page(root / path.split('/')[0] / 'watch/index.html')
        assert index.h1 == 1 and not index.all_iframes, path
        assert prefix + '/' + path in index.links, path
        assert len(page.schema) == 1 and page.schema[0].get('@type') == 'VideoObject', path
        schema = page.schema[0]
        assert schema['embedUrl'] == video_url and schema['mainEntityOfPage'] == base + path, path
        assert schema['thumbnailUrl'] == [thumb] and schema['name'] and schema['description'], path
        assert datetime.fromisoformat(schema['uploadDate']).tzinfo is not None, path
        assert 'contentUrl' not in schema, path
        assert any(x.get('property') == 'og:video' and x.get('content') == video_url for x in page.meta), path
        assert any(x.get('name') == 'twitter:image' and x.get('content') == thumb for x in page.meta), path
    tutorial = Page(root / 'en/library/verify-receive-address/index.html')
    assert not any(x.get('@type') == 'VideoObject' for x in tutorial.schema)
    assert tutorial.all_iframes, 'The supplementary video should still render on the tutorial.'
    language_config = Path(__file__).resolve().parent.parent / 'config/_default/languages.toml'
    languages = tomllib.loads(language_config.read_text(encoding='utf-8'))
    for language in set(languages) - {'en', 'zh'}:
        url = base + language + '/watch/'
        index = Page(root / language / 'watch/index.html')
        assert index.h1 == 1 and not index.all_iframes, language
        page_language = 'pt-br' if language == 'pt-br' else 'en'
        assert prefix + '/' + page_language + '/watch/multisig-setup/' in index.links, language
        assert any(x.get('name') == 'robots' and 'noindex' in x.get('content', '') for x in index.meta), language
        assert url not in sitemap and url not in alternate_links, language
    for path, (video_id, _) in VIDEOS.items():
        if not path.startswith('en/'):
            continue
        for language, notice in [('zh', '此视频为英语。'), ('pt-br', 'Este vídeo está em inglês.')]:
            translated = language + path[2:]
            page = Page(root / translated / 'index.html')
            assert notice in ''.join(page.main_text), translated
            assert page.iframes[0].get('src', '').endswith('/' + video_id), translated
            assert any(x.get('name') == 'robots' and 'noindex' in x.get('content', '') for x in page.meta), translated
            assert base + translated not in sitemap and base + translated not in alternate_links, translated
    print(f'{len(VIDEOS)} watch pages, video metadata, sitemaps, and guide links verified.')


if __name__ == '__main__':
    main()
