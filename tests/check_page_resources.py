#!/usr/bin/env python3
"""Check page-resource-url with bundled files, static paths, and external URLs."""

import shutil
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path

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


def build(root):
    return subprocess.run(["hugo"], cwd=root, text=True, capture_output=True)


with tempfile.TemporaryDirectory(prefix="hugo-resource-url-") as tmp:
    site = Path(tmp)
    write(site, "hugo.toml", '''baseURL = "https://example.org/subdir/"
defaultContentLanguage = "en"
defaultContentLanguageInSubdir = true
[languages.en]
weight = 1
[languages.es]
weight = 2
''')
    name = "layouts/shortcodes/page-resource-url.html"
    (site / name).parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(ROOT / name, site / name)
    write(site, "layouts/_default/single.html", "<html><body>{{ .Content }}</body></html>")
    write(site, "static/images/static.svg", "static resource")
    write(site, "content/test/index.md", '---\ntitle: Test\n---\n')
    write(site, "content/test/shared.pdf", "shared resource")
    write(site, "content/test/index.es.md", '''---
title: Prueba
---
[Bundle]({{< page-resource-url "./shared.pdf?view=1#page=2" >}})
[Absolute static]({{< page-resource-url "/images/static.svg" >}})
[Relative static]({{< page-resource-url "images/static.svg?version=1#icon" >}})
[External]({{< page-resource-url "https://cdn.example.org/icon.svg?size=2#icon" >}})
[Protocol relative]({{< page-resource-url "//cdn.example.org/icon.svg" >}})
''')
    result = build(site)
    assert result.returncode == 0, result.stdout + result.stderr
    page = Links()
    page.feed((site / "public/es/test/index.html").read_text(encoding="utf-8"))
    assert page.hrefs == [
        "/subdir/en/test/shared.pdf?view=1#page=2",
        "/subdir/images/static.svg",
        "/subdir/images/static.svg?version=1#icon",
        "https://cdn.example.org/icon.svg?size=2#icon",
        "//cdn.example.org/icon.svg",
    ], page.hrefs

    with (site / "content/test/index.es.md").open("a", encoding="utf-8") as page:
        page.write('\n[Missing]({{< page-resource-url "missing.pdf" >}})\n')
    result = build(site)
    assert result.returncode != 0
    assert 'page-resource-url: resource "missing.pdf" not found' in result.stdout + result.stderr

print("Bundled, static, external, and missing resource URLs verified.")
