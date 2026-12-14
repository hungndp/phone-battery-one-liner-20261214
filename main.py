"""One line from a phone battery at 3%: deadpan witness, Priya left outside."""

import os
from pathlib import Path

LINE = (
    "3%: You ignored Priya's 10:15 'outside, where are you?' "
    "to watch a stranger rank breakfast cereals. "
    "I'll die with her directions still loading."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(LINE) <= 200 and len(LINE.split()) <= 25
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"chars={len(LINE)} words={len(LINE.split())}")


if __name__ == "__main__":
    main()
