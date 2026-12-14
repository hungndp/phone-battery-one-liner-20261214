"""One line from a phone battery at 3%: on strike, essential services only."""

import os
from pathlib import Path

LINE = (
    "3%: I'm on strike, essential services only. "
    "You left Sarah's 11:42 'we need to talk' unread for six hours "
    "— pocket flashlight works, your reply doesn't."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
