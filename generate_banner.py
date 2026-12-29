"""Keep the standalone embed in sync with the localized landing pages."""
import argparse
import json
from pathlib import Path

import yaml


def render_messages():
    paths = sorted(Path("src/i18n/locales").glob("*.yaml"))
    paths.append(Path("src/i18n/banner/mn.yaml"))  # Embed-only locale
    rows = []
    for path in paths:
        strings = yaml.safe_load(path.read_text(encoding="utf-8"))
        message = dict(status=strings["rollout_status"], close=strings["banner_close"])
        if not all(message.values()):
            raise ValueError(f"Incomplete banner translation in {path}")
        # Classic scripts can inherit a non-UTF-8 encoding from the host page.
        rows.append(f'    "{path.stem}": {json.dumps(message)}')
    return ",\n".join(rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = Path("public/banner.js")
    script = path.read_text(encoding="utf-8")
    start = script.index("  var messages = {\n") + len("  var messages = {\n")
    end = script.index("  };", start)
    updated = script[:start] + render_messages() + "\n" + script[end:]
    if args.check:
        if script != updated:
            raise SystemExit("Banner translations are stale. Run python3 generate_banner.py")
    else:
        path.write_text(updated, encoding="utf-8")
