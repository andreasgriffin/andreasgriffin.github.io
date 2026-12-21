#!/usr/bin/env python3
"""Check localized consulting calendars in the generated Hugo site."""

import base64
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import tomllib

ROOT = Path(__file__).resolve().parent.parent


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.policy = ""
        self.ids = []
        self.links = []
        self.scripts = []
        self.in_script = False
        self.text = []
        self.description = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "content-security-policy":
            self.policy = attrs["content"]
        if tag == "meta" and attrs.get("name") == "description":
            self.description = attrs.get("content", "")
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            self.links.append(attrs.get("href", ""))
        if tag == "script":
            self.in_script = True
            self.scripts.append("")

    def handle_data(self, data):
        self.text.append(data)
        if self.in_script:
            self.scripts[-1] += data

    def handle_endtag(self, tag):
        if tag == "script":
            self.in_script = False


def parse(path):
    page = Page()
    page.feed(path.read_text())
    return page


languages = tomllib.loads((ROOT / "config/_default/languages.toml").read_text())
embeds = ROOT / "assets/consulting-calendars"
for lang in languages:
    source = embeds / f"{lang}.html"
    if not source.exists():
        source = embeds / "en.html"
    ids = re.findall(r'id="(my-cal-inline-[^"]+)"', source.read_text())
    page = parse(ROOT / f"public/{lang}/consulting/index.html")
    if lang != "en":
        content = (ROOT / f"content/consulting/index.{lang}.md").read_text()
        title = re.search(r'^title: "(.+)"$', content, re.M).group(1)
        description = re.search(r'^description: "(.+)"$', content, re.M).group(1)
        heading = re.search(r'^# (.+)$', content, re.M).group(1)
        assert title != "Consulting", lang
        assert description != "Explore and book Bitcoin-Safe consulting appointments.", lang
        assert "consulting-content" not in content, lang
        assert title in [text.strip() for text in page.text], lang
        assert heading in [text.strip() for text in page.text], lang
        assert page.description == description, lang
    rendered_ids = [value for value in page.ids if value.startswith("my-cal-inline-")]
    assert rendered_ids == ids, (lang, rendered_ids, ids)
    assert f"/{lang}/consulting/" in page.links, lang
    home = parse(ROOT / f"public/{lang}/index.html")
    assert f"/{lang}/consulting/" in home.links, lang
    scripts = [script for script in page.scripts if "Cal.ns" in script]
    assert len(scripts) == len(ids), (lang, len(scripts), len(ids))
    for script in scripts:
        digest = base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
        assert f"'sha256-{digest}'" in page.policy, lang

print(f"Consulting calendars and security policy verified for {len(languages)} languages.")
