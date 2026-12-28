#!/usr/bin/env python3
"""Check the consulting landing cards and the localized booking pages."""

from html.parser import HTMLParser
from pathlib import Path
import re
import tomllib

ROOT = Path(__file__).resolve().parent.parent

EVENTS = ("free", "pp", "btc")
CAL_LINKS = {
    "free": {},
    "pp": {
        "de": "bitcoin-safe/expertenberatung-de-pp",
        "fr": "bitcoin-safe/consultation-expert-fr-pp",
        "es": "bitcoin-safe/consulta-experto-es-pp",
        "it": "bitcoin-safe/consulenza-esperto-it-pp",
    },
    "btc": {
        "de": "bitcoin-safe/expertenberatung-de",
        "fr": "bitcoin-safe/consultation-expert-fr",
        "es": "bitcoin-safe/consulta-experto-es",
        "it": "bitcoin-safe/consulenza-esperto-it",
    },
}
DEFAULT_LINKS = {
    "free": "bitcoin-safe/free-15min-handshake",
    "pp": "bitcoin-safe/expert-consultation-pp",
    "btc": "bitcoin-safe/expert-consultation",
}


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.policy = ""
        self.cal_links = []
        self.links = []
        self.script_srcs = []
        self.text = []
        self.description = ""

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "content-security-policy":
            self.policy = attrs["content"]
        if tag == "meta" and attrs.get("name") == "description":
            self.description = attrs.get("content", "")
        if "data-cal-link" in attrs:
            self.cal_links.append(attrs["data-cal-link"])
        if tag == "a":
            self.links.append(attrs.get("href", ""))
        if tag == "script":
            self.script_srcs.append(attrs.get("src", ""))

    def handle_data(self, data):
        self.text.append(data)


def parse(path):
    page = Page()
    page.feed(path.read_text())
    return page


def expected_link(lang, event):
    return CAL_LINKS[event].get(lang, DEFAULT_LINKS[event])


languages = tomllib.loads((ROOT / "config/_default/languages.toml").read_text())
for lang in languages:
    landing = parse(ROOT / f"public/{lang}/consulting/index.html")
    for event in EVENTS:
        assert f"/{lang}/consulting/{event}/" in landing.links, (lang, event)
    assert landing.cal_links == [], (lang, landing.cal_links)
    assert not any("consulting-calendar" in src for src in landing.script_srcs), lang
    assert "https://*.cal.com" not in landing.policy, lang

    if lang != "en":
        content = (ROOT / f"content/consulting/_index.{lang}.md").read_text()
        title = re.search(r'^title: "(.+)"$', content, re.M).group(1)
        description = re.search(r'^description: "(.+)"$', content, re.M).group(1)
        heading = re.search(r'^# (.+)$', content, re.M).group(1)
        assert title != "Consulting", lang
        assert description != "Explore and book Bitcoin-Safe consulting appointments.", lang
        assert title in [text.strip() for text in landing.text], lang
        assert heading in [text.strip() for text in landing.text], lang
        assert landing.description == description, lang
    assert f"/{lang}/consulting/" in landing.links, lang
    home = parse(ROOT / f"public/{lang}/index.html")
    assert f"/{lang}/consulting/" in home.links, lang

    for event in EVENTS:
        page = parse(ROOT / f"public/{lang}/consulting/{event}/index.html")
        assert page.cal_links == [expected_link(lang, event)], (lang, event, page.cal_links)
        assert any("consulting-calendar" in src for src in page.script_srcs), (lang, event)
        assert "https://*.cal.com" in page.policy, (lang, event)
        assert f"/{lang}/consulting/" in page.links, (lang, event)

print(f"Consulting cards and booking pages verified for {len(languages)} languages.")
