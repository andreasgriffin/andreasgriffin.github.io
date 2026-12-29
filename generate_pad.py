#!/usr/bin/env python3
"""Generate the Bitcoin-Safe PAD file from GitHub release data."""

import argparse
import json
import re
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape


DEFAULT_TEMPLATE = Path(__file__).resolve().parent / "pad_template.xml"
DEFAULT_SCREENSHOTS_DIR = Path(__file__).resolve().parent / "static" / "packaging_screenshots" / "win"
DEFAULT_SITE_URL = "https://bitcoin-safe.org"
DEFAULT_REPO = "andreasgriffin/bitcoin-safe"
SCREENSHOT_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
PLACEHOLDER_PATTERN = re.compile(r"\{\{([A-Z0-9_]+)\}\}")
VERSION_HEADING_PATTERN = re.compile(
    r"^\s*(?:#{1,6}\s*)?(?:\*\*)?v?(\d+(?:\.[0-9A-Za-z-]+)+)(?:\*\*)?\s*$"
)
MARKDOWN_LINK_PATTERN = re.compile(r"\[([^\]]+)\]\([^)]+\)")


def normalize_version(tag: str) -> str:
    version = (tag or "").strip()
    if version[:1] in ("v", "V"):
        version = version[1:]
    return version


def release_datetime(release) -> datetime:
    value = release.get("published_at") or release.get("created_at")
    if not value:
        raise ValueError("Release data does not include a publication date")
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def find_setup_asset(release, version: str):
    assets = [asset for asset in release.get("assets") or [] if isinstance(asset, dict)]
    expected_name = f"Bitcoin-Safe-{version}-setup.exe"
    for asset in assets:
        if asset.get("name") == expected_name:
            return asset
    for asset in assets:
        name = asset.get("name") or ""
        if name.lower().endswith("-setup.exe"):
            return asset
    return None


def find_portable_asset(release, version: str):
    assets = [asset for asset in release.get("assets") or [] if isinstance(asset, dict)]
    expected_name = f"Bitcoin-Safe-{version}-portable.exe"
    for asset in assets:
        if asset.get("name") == expected_name:
            return asset
    for asset in assets:
        name = asset.get("name") or ""
        if name.lower().endswith("-portable.exe"):
            return asset
    return None


def setup_filename(version: str, setup_asset) -> str:
    if setup_asset and setup_asset.get("name"):
        return str(setup_asset["name"])
    return f"Bitcoin-Safe-{version}-setup.exe"


def repo_base_url(release) -> str:
    html_url = release.get("html_url") or ""
    match = re.match(r"^(https?://[^/]+/[^/]+/[^/]+)/releases/tag/", html_url)
    if match:
        return match.group(1)
    return f"https://github.com/{DEFAULT_REPO}"


def clean_markdown_line(line: str) -> str:
    text = MARKDOWN_LINK_PATTERN.sub(r"\1", line)
    text = text.replace("**", "").replace("__", "").replace("`", "")
    text = re.sub(r"^\s*[-*+]\s+", "", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_change_info(release, version: str) -> str:
    body = (release.get("body") or "").replace("\r\n", "\n").replace("\r", "\n")
    lines = body.split("\n")
    headings = []
    for index, line in enumerate(lines):
        match = VERSION_HEADING_PATTERN.match(line.strip())
        if match:
            headings.append((index, normalize_version(match.group(1))))

    matching_indices = [index for index, heading in headings if heading == version]
    if matching_indices:
        start = matching_indices[-1]
        end = next((index for index, _ in headings if index > start), len(lines))
        section = lines[start + 1 : end]
    else:
        section = lines

    changes = []
    for line in section:
        if not line.strip():
            continue
        if re.match(r"^\s*#{1,6}\s+", line):
            continue
        cleaned = clean_markdown_line(line)
        if cleaned:
            changes.append(cleaned)

    if changes:
        return "; ".join(changes)
    return "See release notes for details."


def format_file_sizes(setup_asset):
    try:
        size = int((setup_asset or {}).get("size") or 0)
    except (TypeError, ValueError):
        size = 0
    if size <= 0:
        return {"FILE_SIZE_BYTES": "", "FILE_SIZE_K": "", "FILE_SIZE_MB": ""}
    return {
        "FILE_SIZE_BYTES": str(size),
        "FILE_SIZE_K": str(round(size / 1024)),
        "FILE_SIZE_MB": f"{size / (1024 * 1024):.2f}",
    }


def natural_sort_key(path: Path):
    return [
        (0, int(part)) if part.isdigit() else (1, part.lower())
        for part in re.split(r"(\d+)", path.name)
    ]


def list_screenshot_urls(screenshot_dir=None, site_url: str = DEFAULT_SITE_URL):
    directory = Path(DEFAULT_SCREENSHOTS_DIR if screenshot_dir is None else screenshot_dir)
    if not directory.is_dir():
        return []
    screenshots = [
        path
        for path in directory.iterdir()
        if path.is_file() and path.suffix.lower() in SCREENSHOT_EXTENSIONS
    ]
    screenshots.sort(key=natural_sort_key)
    base_url = site_url.rstrip("/")
    return [f"{base_url}/packaging_screenshots/win/{quote(path.name, safe='')}" for path in screenshots]


def build_pad_values(release, screenshot_dir=None, site_url: str = DEFAULT_SITE_URL):
    tag = (release.get("tag_name") or "").strip()
    version = normalize_version(tag)
    if not version:
        raise ValueError("Release data does not include a tag name")

    published = release_datetime(release)
    setup_asset = find_setup_asset(release, version)
    portable_asset = find_portable_asset(release, version)
    filename = setup_filename(version, setup_asset)
    base_url = repo_base_url(release)
    release_notes_url = release.get("html_url") or f"{base_url}/releases/tag/{tag}"
    download_url = (setup_asset or {}).get("browser_download_url") or (
        f"{base_url}/releases/download/{tag}/{filename}"
    )
    secondary_download_url = (portable_asset or {}).get("browser_download_url") or ""

    values = {
        "PROGRAM_VERSION": version,
        "RELEASE_MONTH": f"{published.month:02d}",
        "RELEASE_DAY": f"{published.day:02d}",
        "RELEASE_YEAR": str(published.year),
        "CHANGE_INFO": extract_change_info(release, version),
        "FILENAME": filename,
        "RELEASE_NOTES_URL": release_notes_url,
        "PRIMARY_DOWNLOAD_URL": download_url,
        "SECONDARY_DOWNLOAD_URL": secondary_download_url,
    }
    values.update(format_file_sizes(setup_asset))
    escaped_values = {key: escape(str(value)) for key, value in values.items()}
    escaped_values["APPLICATION_SCREENSHOT_TAGS"] = "\n      ".join(
        f"<Application_Screenshot_URL>{escape(url)}</Application_Screenshot_URL>"
        for url in list_screenshot_urls(screenshot_dir, site_url)
    )
    return escaped_values


def render_pad(
    release,
    template_text: str,
    screenshot_dir=None,
    site_url: str = DEFAULT_SITE_URL,
) -> str:
    values = build_pad_values(release, screenshot_dir=screenshot_dir, site_url=site_url)
    missing = []

    def replace(match):
        key = match.group(1)
        if key not in values:
            missing.append(key)
            return match.group(0)
        return values[key]

    rendered = PLACEHOLDER_PATTERN.sub(replace, template_text)
    if missing:
        raise ValueError("Unknown PAD template placeholders: " + ", ".join(sorted(set(missing))))
    return rendered


def write_pad(
    release,
    template_path,
    output_path,
    screenshot_dir=None,
    site_url: str = DEFAULT_SITE_URL,
) -> None:
    template_text = Path(template_path).read_text(encoding="utf-8")
    rendered = render_pad(
        release, template_text, screenshot_dir=screenshot_dir, site_url=site_url
    )
    output = Path(output_path)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", required=True, help="Path to GitHub release JSON")
    parser.add_argument("--template", default=str(DEFAULT_TEMPLATE), help="Path to PAD XML template")
    parser.add_argument(
        "--screenshots-dir",
        default=str(DEFAULT_SCREENSHOTS_DIR),
        help="Directory containing application screenshots",
    )
    parser.add_argument(
        "--site-url",
        default=DEFAULT_SITE_URL,
        help="Base site URL used for screenshot links",
    )
    parser.add_argument("--output", required=True, help="Path to write the generated PAD XML")
    args = parser.parse_args()

    release = json.loads(Path(args.release).read_text(encoding="utf-8"))
    write_pad(
        release,
        args.template,
        args.output,
        screenshot_dir=args.screenshots_dir,
        site_url=args.site_url,
    )


if __name__ == "__main__":
    main()
