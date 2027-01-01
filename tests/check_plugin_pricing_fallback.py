from pathlib import Path


root = Path(__file__).resolve().parent.parent
catalog = (root / "data/plugin_plans.yaml").read_text()
assert "plans:" in catalog

shortcode = (root / "layouts/shortcodes/plugin-pricing.html").read_text()
assert "site.Data.plugin_plans" in shortcode
assert "warnf" not in shortcode

print("Plugin pricing has a checked-in fallback catalog.")
