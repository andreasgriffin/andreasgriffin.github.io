#!/usr/bin/env python3
"""Check the generated PAD file and its update logic."""

import json
import sys
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import generate_pad


def text(root, path):
    return root.findtext(path)


release = json.loads((ROOT / "data" / "latest_release.json").read_text(encoding="utf-8"))
template = (ROOT / "pad_template.xml").read_text(encoding="utf-8")
pad_path = ROOT / "static" / "pad.xml"
assert pad_path.exists(), "static/pad.xml is missing"
pad_text = pad_path.read_text(encoding="utf-8")
assert pad_text == generate_pad.render_pad(release, template), (
    "static/pad.xml is out of sync with data/latest_release.json"
)

root = ET.fromstring(pad_text)
version = generate_pad.normalize_version(release["tag_name"])
published = generate_pad.release_datetime(release)
setup_asset = generate_pad.find_setup_asset(release, version)
setup_name = generate_pad.setup_filename(version, setup_asset)

assert text(root, "Program_Info/Program_Version") == version
assert text(root, "Program_Info/Program_Release_Month") == f"{published.month:02d}"
assert text(root, "Program_Info/Program_Release_Day") == f"{published.day:02d}"
assert text(root, "Program_Info/Program_Release_Year") == str(published.year)
assert text(root, "Program_Info/File_Info/Filename_Versioned") == setup_name
assert text(root, "Program_Info/File_Info/Filename_Long") == setup_name
assert text(root, "Program_Info/File_Info/File_Size_Bytes") == str(setup_asset["size"])
assert text(root, "Program_Info/File_Info/File_Size_K") == str(round(setup_asset["size"] / 1024))
assert text(root, "Program_Info/File_Info/File_Size_MB") == f"{setup_asset['size'] / (1024 * 1024):.2f}"
assert text(root, "Program_Info/Program_Release_Notes_URL") == release["html_url"]
assert text(root, "Web_Info/Download_URLs/Primary_Download_URL") == setup_asset["browser_download_url"]
portable_asset = generate_pad.find_portable_asset(release, version)
assert text(root, "Web_Info/Download_URLs/Secondary_Download_URL") == (
    portable_asset["browser_download_url"] if portable_asset else ""
)
assert [node.text for node in root.findall("Web_Info/Application_URLs/Application_Screenshot_URL")] == [
    f"https://bitcoin-safe.org/packaging_screenshots/win/{number:02d}.jpg"
    for number in range(1, 8)
]
assert text(root, "Web_Info/Application_URLs/Application_Video_URL") == "https://bitcoin-safe.org/videos/bitcoin-safe.webm?v=cf4b350"
assert (ROOT / "static/videos/bitcoin-safe.webm").is_file()
assert text(root, "Web_Info/Application_URLs/Application_XML_File_URL") == "https://bitcoin-safe.org/pad.xml"
assert text(root, "Web_Info/Application_URLs/Application_Icon_URL") == (
    "https://bitcoin-safe.org/images/logo/icon-big.png"
)
assert text(root, "Program_Info/Program_Change_Info") == generate_pad.extract_change_info(release, version)

sample_release = {
    "tag_name": "v1.2.3",
    "html_url": "https://github.com/example/app/releases/tag/v1.2.3",
    "published_at": "2025-01-05T12:00:00Z",
    "body": "**v1.2.3**\r\n- Fixed crash & improved speed\r\n- Added [new feature](https://example.org)\r\n",
    "assets": [
        {"name": "other.zip", "size": 10, "browser_download_url": "https://example.org/other.zip"},
        {
            "name": "App-1.2.3-setup.exe",
            "size": 1048576,
            "browser_download_url": "https://example.org/App-1.2.3-setup.exe",
        },
        {
            "name": "App-1.2.3-portable.exe",
            "size": 900000,
            "browser_download_url": "https://example.org/App-1.2.3-portable.exe",
        },
    ],
}
sample_root = ET.fromstring(generate_pad.render_pad(sample_release, template))
assert text(sample_root, "Program_Info/Program_Version") == "1.2.3"
assert text(sample_root, "Program_Info/Program_Release_Month") == "01"
assert text(sample_root, "Program_Info/Program_Release_Day") == "05"
assert text(sample_root, "Program_Info/Program_Release_Year") == "2025"
assert text(sample_root, "Program_Info/Program_Change_Info") == "Fixed crash & improved speed; Added new feature"
assert text(sample_root, "Program_Info/File_Info/Filename_Versioned") == "App-1.2.3-setup.exe"
assert text(sample_root, "Program_Info/File_Info/File_Size_Bytes") == "1048576"
assert text(sample_root, "Program_Info/File_Info/File_Size_K") == "1024"
assert text(sample_root, "Program_Info/File_Info/File_Size_MB") == "1.00"
assert text(sample_root, "Program_Info/Program_Release_Notes_URL") == sample_release["html_url"]
assert text(sample_root, "Web_Info/Download_URLs/Primary_Download_URL") == (
    "https://example.org/App-1.2.3-setup.exe"
)
assert text(sample_root, "Web_Info/Download_URLs/Secondary_Download_URL") == (
    "https://example.org/App-1.2.3-portable.exe"
)

minimal_release = {
    "tag_name": "3.0.0",
    "html_url": "https://github.com/andreasgriffin/bitcoin-safe/releases/tag/3.0.0",
    "published_at": "2026-06-07T08:30:00Z",
    "body": "",
    "assets": [],
}
minimal_root = ET.fromstring(generate_pad.render_pad(minimal_release, template))
assert text(minimal_root, "Program_Info/Program_Release_Month") == "06"
assert text(minimal_root, "Program_Info/Program_Release_Day") == "07"
assert text(minimal_root, "Program_Info/File_Info/Filename_Versioned") == "Bitcoin-Safe-3.0.0-setup.exe"
assert text(minimal_root, "Program_Info/File_Info/File_Size_Bytes") == ""
assert text(minimal_root, "Program_Info/File_Info/File_Size_K") == ""
assert text(minimal_root, "Program_Info/File_Info/File_Size_MB") == ""
assert text(minimal_root, "Web_Info/Download_URLs/Primary_Download_URL") == (
    "https://github.com/andreasgriffin/bitcoin-safe/releases/download/3.0.0/Bitcoin-Safe-3.0.0-setup.exe"
)
assert text(minimal_root, "Web_Info/Download_URLs/Secondary_Download_URL") == ""
assert text(minimal_root, "Program_Info/Program_Change_Info") == "See release notes for details."

with tempfile.TemporaryDirectory() as screenshot_tmp:
    screenshot_dir = Path(screenshot_tmp)
    (screenshot_dir / "shot 10.png").write_bytes(b"")
    (screenshot_dir / "shot 2.png").write_bytes(b"")
    (screenshot_dir / "notes.txt").write_text("ignore", encoding="utf-8")
    screenshot_root = ET.fromstring(
        generate_pad.render_pad(
            minimal_release,
            template,
            screenshot_dir=screenshot_dir,
            site_url="https://example.org/",
        )
    )
    assert [
        node.text
        for node in screenshot_root.findall("Web_Info/Application_URLs/Application_Screenshot_URL")
    ] == [
        "https://example.org/packaging_screenshots/win/shot%202.png",
        "https://example.org/packaging_screenshots/win/shot%2010.png",
    ]
    missing_screenshots = ET.fromstring(
        generate_pad.render_pad(
            minimal_release, template, screenshot_dir=screenshot_dir / "missing"
        )
    )
    assert missing_screenshots.findall("Web_Info/Application_URLs/Application_Screenshot_URL") == []

try:
    generate_pad.build_pad_values({"tag_name": "1.0.0"})
except ValueError:
    pass
else:
    raise AssertionError("Missing release date should raise ValueError")

public_pad = ROOT / "public" / "pad.xml"
if (ROOT / "public").is_dir():
    assert public_pad.exists(), "public/pad.xml is missing after Hugo build"
    assert public_pad.read_text(encoding="utf-8") == pad_text

print("PAD file generation, release fields, and build output verified.")
