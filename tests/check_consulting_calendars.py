#!/usr/bin/env python3
"""Check the consulting landing cards and the localized booking pages."""

from html.parser import HTMLParser
from pathlib import Path
import json
import re
import tomllib

ROOT = Path(__file__).resolve().parent.parent

EVENTS = ("free", "btc")
CAL_LINKS = {
    "free": {
        "fr": "bitcoin-safe/appel-orientation-fr",
        "es": "bitcoin-safe/llamada-orientacion-es",
        "it": "bitcoin-safe/chiamata-orientamento-it",
    },
    "btc": {
        "de": "bitcoin-safe/expertenberatung-de",
        "fr": "bitcoin-safe/consultation-expert-fr",
        "es": "bitcoin-safe/consulta-experto-es",
        "it": "bitcoin-safe/consulenza-esperto-it",
    },
}
DEFAULT_LINKS = {
    "free": "bitcoin-safe/orientation-call-en",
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


I18N_KEYS = (
    "consulting_cards_label",
    "consulting_card_free_title",
    "consulting_card_free_meta",
    "consulting_card_free_price",
    "consulting_card_free_goals",
    "consulting_card_free_plan",
    "consulting_card_free_cta",
    "consulting_card_paid_label",
    "consulting_card_paid_meta",
    "consulting_card_paid_intro",
    "consulting_card_paid_setup",
    "consulting_card_paid_hardware",
    "consulting_card_paid_signatures",
    "consulting_card_paid_recovery",
    "consulting_card_paid_troubleshooting",
    "consulting_card_btc_price",
    "consulting_card_btc_cta",
    "consulting_back",
    "consulting_safety_note",
    "consulting_donation_note",
)
PRICE_KEYS = {"consulting_card_btc_price"}


def read_i18n(lang):
    values = {}
    for line in (ROOT / f"i18n/{lang}.yaml").read_text().splitlines():
        match = re.match(r'^(consulting_[a-z_]+): (".*")$', line)
        if match:
            values[match.group(1)] = json.loads(match.group(2))
    return values


def front_matter(path):
    text = path.read_text()
    return {
        "title": re.search(r'^title: (".*")$', text, re.M).group(1),
        "description": re.search(r'^description: (".*")$', text, re.M).group(1),
    }


languages = tomllib.loads((ROOT / "config/_default/languages.toml").read_text())
en_i18n = read_i18n("en")
assert set(en_i18n) == set(I18N_KEYS), sorted(set(I18N_KEYS) ^ set(en_i18n))
en_pages = {event: front_matter(ROOT / f"content/consulting/{event}/index.md") for event in EVENTS}
en_texts = {value for key, value in en_i18n.items() if key not in PRICE_KEYS}
for lang in languages:
    landing = parse(ROOT / f"public/{lang}/consulting/index.html")
    for event in EVENTS:
        assert f"/{lang}/consulting/{event}/" in landing.links, (lang, event)
    assert not any("/consulting/pp/" in link for link in landing.links), lang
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

    i18n = read_i18n(lang)
    assert set(i18n) == set(I18N_KEYS), (lang, sorted(set(I18N_KEYS) ^ set(i18n)))
    # Hugo serves the pt-br strings on pt pages, so check against those.
    rendered_i18n = read_i18n("pt-br") if lang == "pt" else i18n
    landing_text = [text.strip() for text in landing.text]
    assert landing_text.index(rendered_i18n["consulting_safety_note"]) < landing_text.index(rendered_i18n["consulting_donation_note"]), lang
    for suffix in ("free_goals", "free_plan", "paid_intro", "paid_setup", "paid_hardware",
                   "paid_signatures", "paid_recovery", "paid_troubleshooting"):
        assert rendered_i18n[f"consulting_card_{suffix}"] in landing_text, (lang, suffix)
    for key in I18N_KEYS:
        if key in PRICE_KEYS:
            assert i18n[key] == en_i18n[key], (lang, key)
        elif lang != "en":
            assert i18n[key] != en_i18n[key], (lang, key)
    if lang != "en":
        for key in ("consulting_donation_note", "consulting_card_free_title", "consulting_card_free_price",
                    "consulting_card_paid_label", "consulting_card_btc_cta"):
            assert rendered_i18n[key] in landing_text, (lang, key)
        for english in en_texts:
            assert english not in landing_text, (lang, english)

    for event in EVENTS:
        page = parse(ROOT / f"public/{lang}/consulting/{event}/index.html")
        assert page.cal_links == [expected_link(lang, event)], (lang, event, page.cal_links)
        assert any("consulting-calendar" in src for src in page.script_srcs), (lang, event)
        assert "https://*.cal.com" in page.policy, (lang, event)
        assert f"/{lang}/consulting/" in page.links, (lang, event)
        fields = front_matter(ROOT / f"content/consulting/{event}/index.{lang}.md" if lang != "en"
                              else ROOT / f"content/consulting/{event}/index.md")
        page_text = [text.strip() for text in page.text]
        assert page_text.count(json.loads(fields["title"])) >= 1, (lang, event, "title")
        assert json.loads(fields["description"]) in page_text, (lang, event, "description")
        assert any(rendered_i18n["consulting_back"] in text for text in page_text), (lang, event, "back")
        assert rendered_i18n["consulting_donation_note"] in page_text, (lang, event, "note")
        if lang != "en":
            for key in fields:
                assert fields[key] != en_pages[event][key], (lang, event, key)
            for english in en_texts:
                assert english not in page_text, (lang, event, english)

print(f"Consulting cards and booking pages verified for {len(languages)} languages.")
