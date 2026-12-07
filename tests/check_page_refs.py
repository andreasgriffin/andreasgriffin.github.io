#!/usr/bin/env python3
"""Exercise localized page references using a small isolated Hugo site."""

import shutil
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.hrefs.extend(value for key, value in attrs if key == "href" and value)


def write(root, name, content):
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def build(root, succeeds=True):
    result = subprocess.run(["hugo"], cwd=root, text=True, capture_output=True)
    if succeeds and result.returncode:
        raise AssertionError(result.stderr)
    if not succeeds and result.returncode == 0:
        raise AssertionError("A reference to a nonexistent page must fail the build")
    return result


def get_links(root):
    parser = Links()
    parser.feed((root / "public/es/test/index.html").read_text(encoding="utf-8"))
    return [urlsplit(href) for href in parser.hrefs]


with tempfile.TemporaryDirectory(prefix="hugo-page-ref-") as tmp:
    site = Path(tmp)
    write(site, "hugo.toml", '''baseURL = "https://example.org/subdir/"
defaultContentLanguage = "en"
defaultContentLanguageInSubdir = true
[languages.en]
weight = 1
[languages.es]
weight = 2
''')
    for name in ("layouts/partials/page-ref.html", "layouts/shortcodes/ref-fallback.html"):
        (site / name).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / name, site / name)
    write(site, "layouts/_default/single.html", '''<html><body>{{ .Content }}
<a href="{{ partial "page-ref.html" (dict "page" . "path" "/english-only/") }}">Template</a>
</body></html>''')
    write(site, "content/shared/index.md", '---\ntitle: Shared\n---\n')
    write(site, "content/shared/index.es.md", '---\ntitle: Compartida\n---\n')
    write(site, "content/english-only/index.md", '---\ntitle: English\n---\n')
    write(site, "content/test/index.es.md", '''---
title: Test
---
[Shared]({{< ref-fallback "/shared/#section" >}})
[Fallback]({{< ref-fallback "/english-only/?q=one&sort=2#spot" >}})
[This page]({{< ref-fallback "#here" >}})
''')
    build(site)
    shared, fallback, current, template = get_links(site)
    assert (shared.path, shared.fragment) == ("/subdir/es/shared/", "section")
    assert (fallback.path, fallback.query, fallback.fragment) == (
        "/subdir/en/english-only/", "q=one&sort=2", "spot"
    )
    assert (current.path, current.fragment) == ("/subdir/es/test/", "here")
    assert template.path == "/subdir/en/english-only/"

    write(site, "content/english-only/index.es.md", '---\ntitle: Español\n---\n')
    build(site)
    assert get_links(site)[1].path == "/subdir/es/english-only/"
    assert get_links(site)[3].path == "/subdir/es/english-only/"

    with (site / "content/test/index.es.md").open("a", encoding="utf-8") as page:
        page.write('\n[Missing]({{< ref-fallback "/missing/" >}})\n')
    failed = build(site, succeeds=False)
    assert 'page-ref: page' in failed.stdout + failed.stderr, failed.stdout + failed.stderr

print("Localized, fallback, anchored, query-string, and missing page references verified.")
