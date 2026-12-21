#!/usr/bin/env python3
"""Write the one-line AI-stocks-versus-Bitcoin call to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Bitcoin will outperform AI stocks over the next year: their earnings "
    "bar is set at perfection, while looser money chases coins no miner "
    "can mint faster to meet demand."
)


def main() -> int:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
