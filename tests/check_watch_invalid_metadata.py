#!/usr/bin/env python3
"""Make incomplete watch-page metadata fail the build instead of publishing invalid schema."""
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

with tempfile.TemporaryDirectory(prefix='hugo-watch-metadata-') as tmp:
    site = Path(tmp)
    for directory in ('layouts/watch', 'layouts/partials/video', 'layouts/_default', 'content/watch'):
        (site / directory).mkdir(parents=True)
    shutil.copy(ROOT / 'layouts/watch/single.html', site / 'layouts/watch/single.html')
    shutil.copy(ROOT / 'layouts/partials/video/upload-date.html', site / 'layouts/partials/video/upload-date.html')
    (site / 'hugo.toml').write_text('baseURL = "https://example.org/"\n', encoding='utf-8')
    (site / 'layouts/_default/baseof.html').write_text('{{ block "main" . }}{{ end }}', encoding='utf-8')
    source = site / 'content/watch/demo.md'

    def build(video_id, title, date):
        source.write_text(f'''---
title: Example
description: Example video.
youtube_id: "{video_id}"
video_title: "{title}"
video_upload_date: "{date}"
---
''', encoding='utf-8')
        return subprocess.run(['hugo', '--source', str(site)], stdout=subprocess.DEVNULL,
                              stderr=subprocess.PIPE).returncode

    assert build('OSAmVnqenso', 'Video title', '2025-01-02T03:04:05Z') == 0
    for video_id, title, date in [
        ('OSAmVnqenso', 'Video title', '2025-01-02'),
        ('OSAmVnqenso', 'Video title', '2025-02-30T03:04:05Z'),
        ('OSAmVnqenso', 'Video title', '2999-01-02T03:04:05Z'),
        ('bad-id', 'Video title', '2025-01-02T03:04:05Z'),
        ('OSAmVnqenso', '', '2025-01-02T03:04:05Z'),
    ]:
        assert build(video_id, title, date) != 0, (video_id, title, date)
    print('Watch pages reject missing or invalid video IDs, titles, and upload timestamps.')
