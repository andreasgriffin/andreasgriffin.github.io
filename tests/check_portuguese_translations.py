import re
import tomllib
from pathlib import Path


root = Path(__file__).resolve().parent.parent
english_keys = set(re.findall(r"^([A-Za-z0-9_-]+):", (root / "i18n/en.yaml").read_text(), re.MULTILINE))

for language in ("pt", "pt-br"):
    catalog = root / "i18n" / f"{language}.toml"
    translations = tomllib.loads(catalog.read_text())
    missing = sorted(english_keys - set(translations))
    assert not missing, f"{catalog}: missing translation keys: {', '.join(missing)}"

print("Portuguese and Brazilian Portuguese translation catalogs are complete.")
