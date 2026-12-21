"""Write the make.fun dad text entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Got it. My advice: BUY THE GOOD DUCT TAPE, not the dollar store kind. "
    "It will outlive us both. Love, Dad."
)
LIMIT = 160


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} characters, limit is {LIMIT}"
    assert "\n" not in ENTRY, "entry must be one line"

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / "entry.txt"
    out_file.write_text(ENTRY, encoding="utf-8")

    print(ENTRY)
    print(f"Characters: {len(ENTRY)}/{LIMIT}")
    print(f"Wrote: {out_file}")


if __name__ == "__main__":
    main()
