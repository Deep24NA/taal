"""Export the FastAPI OpenAPI schema to backend/openapi.json.

Run with `poe openapi`. Use `poe openapi-check` in CI to fail if the committed
file is out of date.
"""

import json
import sys
from pathlib import Path

from main import app

OUTPUT = Path(__file__).resolve().parent.parent / "openapi.json"


def render() -> str:
    return json.dumps(app.openapi(), indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    content = render()
    if "--check" in sys.argv:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != content:
            print("openapi.json is out of date. Run `poe openapi`.")
            return 1
        print("openapi.json is up to date.")
        return 0
    OUTPUT.write_text(content, encoding="utf-8")
    print(f"Wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
