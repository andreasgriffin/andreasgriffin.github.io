#!/usr/bin/env python3
"""Map a local Search Console export to Hugo content paths."""
import argparse
import csv
import json
import subprocess
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent


class Canonical(HTMLParser):
    def __init__(self):
        super().__init__()
        self.url = None

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == 'link' and 'canonical' in values.get('rel', '').split():
            self.url = values.get('href')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', default='.gsc-data/search-performance.json')
    parser.add_argument('--output', default='.gsc-data/page-query-map.csv')
    parser.add_argument('--hugo', default='hugo', help='Hugo executable')
    parser.add_argument('--build-dir', help='Production build directory for resolving generated Hugo aliases')
    args = parser.parse_args()
    raw = subprocess.check_output([args.hugo, 'list', 'all'], cwd=ROOT, text=True)
    source = {row['permalink']: row['path'] for row in csv.DictReader(raw.splitlines())}
    data = json.loads(Path(args.input).read_text(encoding='utf-8'))
    host = urlsplit(data['base_url']).netloc
    build = Path(args.build_dir).resolve() if args.build_dir else None
    alias_cache = {}

    def resolve(url):
        if url in source:
            return source[url], 'direct'
        if build and urlsplit(url).netloc == host:
            if url not in alias_cache:
                path = build / unquote(urlsplit(url).path).lstrip('/')
                if path.is_dir():
                    path /= 'index.html'
                if path.is_file() and path.suffix == '.html':
                    tag = Canonical()
                    tag.feed(path.read_text(encoding='utf-8'))
                    alias_cache[url] = tag.url
                else:
                    alias_cache[url] = None
            if alias_cache[url] in source:
                return source[alias_cache[url]], 'generated canonical/alias'
        return '', 'not mapped to a Markdown file'

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    import os
    fd = os.open(output, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['period', 'start', 'end', 'dimension', 'url', 'query', 'clicks', 'impressions', 'ctr', 'position', 'source', 'mapping'])
        for label, period in data['periods'].items():
            for dimension in ('pages', 'page_queries'):
                for row in period[dimension]:
                    url = row['keys'][0]
                    path, method = resolve(url)
                    query = row['keys'][1] if dimension == 'page_queries' else ''
                    writer.writerow([label, period['start'], period['end'], dimension, url, query,
                                     row['clicks'], row['impressions'], row['ctr'], row['position'], path, method])
    print(f'Page and page/query mapping written to {output}. Unmapped URLs may be homepages, taxonomies, files, subdomains, or retired pages.')


if __name__ == '__main__':
    main()
