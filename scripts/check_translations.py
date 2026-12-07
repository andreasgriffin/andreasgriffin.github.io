#!/usr/bin/env python3
"""Check that Hugo recognizes the site's translated Markdown files."""

import csv
import io
import subprocess
import sys
import tomllib
from pathlib import Path
from urllib.parse import urlparse


languages = tomllib.loads(Path("config/_default/languages.toml").read_text())
listed = {
    row["path"]: row
    for row in csv.DictReader(
        io.StringIO(subprocess.check_output(["hugo", "list", "all"], text=True))
    )
}
errors = []
checked_bundles = (
    Path("content/library/wallet-comparisons"),
    Path("content/library/inheritance-export"),
)
for path in Path("content").rglob("*.md"):
    parts = path.name.split(".")
    if len(parts) != 3:
        continue
    language = parts[1]
    if language not in languages:
        errors.append(f"{path}: suffix {language!r} is not a configured language")
        continue
    if not any(path.is_relative_to(bundle) for bundle in checked_bundles):
        continue
    row = listed.get(str(path))
    if row is None or not urlparse(row["permalink"]).path.startswith(f"/{language}/"):
        errors.append(f"{path}: Hugo did not assign the page to {language}")

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print("Translation suffixes and checked page languages verified.")
