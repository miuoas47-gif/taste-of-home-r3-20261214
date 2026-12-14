#!/usr/bin/env python3
"""Write a one-line homestyle dish and its single best cooking trick."""

import os
from pathlib import Path

LINE = (
    "Mom's beef rendang: pound 3 tbsp mahogany-toasted coconut into oily "
    "kerisik, stir it through only for the last 15 minutes, and the sauce "
    "turns glossy, smoky-sweet, and clings to tender beef."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        output_dir.mkdir(parents=True, exist_ok=True)
        target = output_dir / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
