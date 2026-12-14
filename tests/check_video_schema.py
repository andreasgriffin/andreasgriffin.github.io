#!/usr/bin/env python3
"""Check video structured data on all locally generated sitemap pages."""
import argparse
import json
import re
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

TIMESTAMP = re.compile(r'^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]+)?(?:Z|[+-][0-9]{2}:[0-9]{2})$')


class JsonLd(HTMLParser):
    def __init__(self):
        super().__init__()
        self.blocks = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        if tag == 'script' and dict(attrs).get('type') == 'application/ld+json':
            self.current = []

    def handle_data(self, data):
        if self.current is not None:
            self.current.append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self.current is not None:
            self.blocks.append(json.loads(''.join(self.current)))
            self.current = None


def objects(value):
    if isinstance(value, dict):
        types = value.get('@type', [])
        if types == 'VideoObject' or isinstance(types, list) and 'VideoObject' in types:
            yield value
        for child in value.values():
            yield from objects(child)
    elif isinstance(value, list):
        for child in value:
            yield from objects(child)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build-dir', default='public')
    root = Path(parser.parse_args().build_dir)
    index = ElementTree.parse(root / 'sitemap.xml')
    entries = index.findall('.//{*}loc')
    first = urlsplit(entries[0].text)
    prefix = first.path.rsplit('/', 2)[0] + '/'

    def local_file(url):
        path = urlsplit(url).path
        assert path.startswith(prefix), url
        return root / unquote(path[len(prefix):])

    urls = []
    for item in entries:
        sitemap = local_file(item.text)
        urls.extend(x.text for x in ElementTree.parse(sitemap).findall('.//{*}url/{*}loc'))
    total = 0
    for url in urls:
        file = local_file(url)
        if file.is_dir():
            file /= 'index.html'
        if file.suffix != '.html':
            continue
        page = JsonLd()
        page.feed(file.read_text(encoding='utf-8'))
        for block in page.blocks:
            for video in objects(block):
                total += 1
                assert isinstance(video.get('name'), str) and video['name'].strip(), url
                value = video.get('uploadDate')
                assert isinstance(value, str) and TIMESTAMP.fullmatch(value), url
                timestamp = datetime.fromisoformat(value.replace('Z', '+00:00'))
                assert timestamp.tzinfo is not None and timestamp <= datetime.now(timezone.utc), url
                assert not value.endswith('-00:00'), url
                thumbnails = video.get('thumbnailUrl')
                if isinstance(thumbnails, str):
                    thumbnails = [thumbnails]
                assert isinstance(thumbnails, list) and thumbnails, url
                for thumb in thumbnails:
                    assert isinstance(thumb, str), url
                    parsed = urlsplit(thumb)
                    assert parsed.scheme == 'https' and parsed.netloc, url
                    if parsed.netloc == first.netloc:
                        assert local_file(thumb).is_file(), url
    assert total, 'No VideoObject metadata found in the sitemap.'
    print(f'Validated upload timestamps and thumbnail URLs for {total} VideoObject entries.')


if __name__ == '__main__':
    main()
