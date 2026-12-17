"""Leave one small, polite note after a very large accident."""

import os
from pathlib import Path

NOTE = (
    "I'm so sorry — I deleted production. The kettle's on, the plants "
    "are watered, and I'll tell the customers myself, slowly, with biscuits."
)


def main() -> None:
    if not 1 <= len(NOTE) <= 200:
        raise ValueError("note must fit the 1-200 character gate")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
