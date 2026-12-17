"""Write the smart fridge's 2 AM group-chat line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "2 AM update: fourth door opening, and he's eating shredded "
    "cheese by the handful in my light like a raccoon with a mortgage."
)


def main() -> None:
    assert 1 <= len(LINE) <= 180, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
