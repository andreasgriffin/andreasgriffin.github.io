#!/usr/bin/env python3
"""Check native-video schema is emitted only for complete, real metadata."""
import json
import os
import shutil
import subprocess
import tempfile
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Output(HTMLParser):
    def __init__(self):
        super().__init__()
        self.videos = 0
        self.blocks = []
        self.script = None

    def handle_starttag(self, tag, attrs):
        if tag == 'video':
            self.videos += 1
        if tag == 'script' and dict(attrs).get('type') == 'application/ld+json':
            self.script = []

    def handle_data(self, text):
        if self.script is not None:
            self.script.append(text)

    def handle_endtag(self, tag):
        if tag == 'script' and self.script is not None:
            self.blocks.append(json.loads(''.join(self.script)))
            self.script = None


with tempfile.TemporaryDirectory(prefix='hugo-video-shortcode-') as tmp:
    site = Path(tmp)
    (site / 'layouts/shortcodes').mkdir(parents=True)
    (site / 'layouts/partials/video').mkdir(parents=True)
    (site / 'layouts/_default').mkdir(parents=True)
    (site / 'content/demo').mkdir(parents=True)
    shutil.copy(ROOT / 'layouts/shortcodes/video.html', site / 'layouts/shortcodes/video.html')
    shutil.copy(ROOT / 'layouts/partials/video/upload-date.html', site / 'layouts/partials/video/upload-date.html')
    (site / 'hugo.toml').write_text('baseURL = "https://example.org/"\n', encoding='utf-8')
    (site / 'layouts/_default/single.html').write_text('{{ .Content }}', encoding='utf-8')
    (site / 'content/demo/index.md').write_text('''---
title: Demonstration
---
{{< video src="clip.mp4" poster="preview.jpg" name="Actual title" uploadDate="2025-01-02T03:04:05Z" >}}
{{< video src="clip.mp4" poster="preview.jpg" name="Offset title" uploadDate="2025-01-02T03:04:05.123+05:30" >}}
{{< video src="clip.mp4" poster="missing.jpg" name="Missing poster" uploadDate="2025-01-02T03:04:05Z" >}}
{{< video src="clip.mp4" poster="preview.jpg" name="Date only" uploadDate="2025-01-02" >}}
{{< video src="clip.mp4" poster="preview.jpg" name="Missing timezone" uploadDate="2025-01-02T03:04:05" >}}
{{< video src="clip.mp4" poster="preview.jpg" name="Invalid date" uploadDate="2025-02-30T03:04:05Z" >}}
{{< video src="clip.mp4" poster="preview.jpg" name="Invalid offset" uploadDate="2025-01-02T03:04:05+15:00" >}}
{{< video src="clip.mp4" poster="preview.jpg" name="Unknown offset" uploadDate="2025-01-02T03:04:05-00:00" >}}
{{< video src="clip.mp4" poster="preview.jpg" name="Future date" uploadDate="2999-01-02T03:04:05Z" >}}
{{< video src="clip.mp4" poster="preview.jpg" name="No date" >}}
{{< video src="clip.mp4" poster="preview.jpg" uploadDate="2025-01-02T03:04:05Z" >}}
''', encoding='utf-8')
    (site / 'content/demo/clip.mp4').write_bytes(b'video')
    (site / 'content/demo/preview.jpg').write_bytes(b'poster')
    subprocess.run(['hugo', '--source', str(site)], check=True, stdout=subprocess.DEVNULL,
                   stderr=subprocess.PIPE, env=os.environ.copy())
    output = Output()
    output.feed((site / 'public/demo/index.html').read_text(encoding='utf-8'))
    assert output.videos == 11 and len(output.blocks) == 2
    video = output.blocks[0]
    assert video['@type'] == 'VideoObject' and video['name'] == 'Actual title'
    assert video['contentUrl'] == 'https://example.org/demo/clip.mp4'
    assert video['thumbnailUrl'] == 'https://example.org/demo/preview.jpg'
    assert video['uploadDate'] == '2025-01-02T03:04:05Z'
    assert output.blocks[1]['uploadDate'] == '2025-01-02T03:04:05.123+05:30'
    assert 'embedUrl' not in video and 'description' not in video
    print('Native video metadata requires a valid timezone-qualified timestamp, title, and existing video thumbnail.')
