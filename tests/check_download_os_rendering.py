from html.parser import HTMLParser
import json
from pathlib import Path


class DownloadPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.section = None
        self.panels = {}
        self.tabs = {}
        self.current_tab = None
        self.script = False
        self.tablist_hidden = False
        self.in_table = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if attrs.get('id') == 'download-os-tabs':
            self.tablist_hidden = 'hidden' in attrs
        if tag == 'button' and attrs.get('id', '').startswith('download-'):
            self.current_tab = attrs['id']
            self.tabs[self.current_tab] = {'controls': attrs.get('aria-controls'), 'icon': None}
        if tag == 'img' and self.current_tab:
            self.tabs[self.current_tab]['icon'] = attrs.get('src')
        if tag == 'section' and attrs.get('id', '').startswith('download-'):
            assert self.section is None, 'OS panels must not be nested'
            self.section = attrs['id']
            self.panels[self.section] = {'hidden': 'hidden' in attrs, 'content': '', 'before_table': '', 'table_content': '', 'table_seen': False, 'links': []}
        if self.section and tag == 'table':
            self.in_table = True
            self.panels[self.section]['table_seen'] = True
        if self.section and tag == 'a':
            self.panels[self.section]['links'].append(attrs.get('href', ''))
        if tag == 'script' and attrs.get('src', '').endswith('/js/download-os-tabs.js'):
            self.script = True

    def handle_endtag(self, tag):
        if tag == 'button':
            self.current_tab = None
        if tag == 'table':
            self.in_table = False
        if tag == 'section' and self.section:
            self.section = None

    def handle_data(self, data):
        if self.section:
            panel = self.panels[self.section]
            panel['content'] += data
            if self.in_table:
                panel['table_content'] += data
            elif not panel['table_seen']:
                panel['before_table'] += data


release = json.loads(Path('data/latest_release.json').read_text())

for source in Path('content/download').glob('index*.md'):
    language = 'en' if source.name == 'index.md' else source.name[len('index.'):-len('.md')]
    output = Path('public') / language / 'download/index.html'
    page = DownloadPage()
    page.feed(output.read_text())
    assert page.tablist_hidden and page.script, language
    for platform in ('windows', 'linux', 'macos'):
        panel = f'download-{platform}'
        assert not page.panels[panel]['hidden'], (language, platform)
        assert page.tabs[f'{panel}-tab']['controls'] == panel, (language, platform)
        assert page.tabs[f'{panel}-tab']['icon'], (language, platform)
    mac = page.panels['download-macos']
    assert 'yes | brew trust --formula andreasgriffin/bitcoin-safe/bitcoin-safe' in mac['before_table'], language
    assert 'brew install --cask -y andreasgriffin/bitcoin-safe/bitcoin-safe-app' in mac['before_table'], language
    assert 'brew install' not in mac['table_content'], language
    assert 'flatpak install flathub org.bitcoin_safe.BitcoinSafe' in page.panels['download-linux']['content'], language
    assert any(link.startswith('flatpak+https://') for link in page.panels['download-linux']['links']), language
    for asset in release['assets']:
        name = asset['name'].lower()
        for platform, suffixes in [('windows', ('.exe', '.msi')), ('macos', ('.dmg', '.pkg')), ('linux', ('.appimage', '.deb', '.rpm', '.snap', '.flatpak', '.tar.gz'))]:
            if name.endswith(suffixes):
                assert asset['browser_download_url'] in page.panels[f'download-{platform}']['links'], (language, name)

    for asset in release['assets']:
        name = asset['name']
        if not name.endswith('.asc'):
            continue
        binary = name[:-4].lower()
        if binary.endswith(('.exe', '.msi')):
            expected = 'windows'
        elif binary.endswith(('.dmg', '.pkg')):
            expected = 'macos'
        elif binary.endswith(('.appimage', '.deb', '.rpm', '.snap', '.flatpak', '.tar.gz')):
            expected = 'linux'
        elif binary.endswith('.apk'):
            expected = 'android'
        else:
            expected = 'other'
        for platform in ('windows', 'linux', 'macos', 'android', 'other'):
            command = f'gpg --verify {name}'
            assert (command in page.panels[f'download-{platform}']['content']) == (platform == expected), (language, name, platform)

print('Rendered download pages contain platform tabs and installation instructions')
