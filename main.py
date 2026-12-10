#!/usr/bin/env python3
"""The Printer Excuse Open (Akun 1 / @joyboy1).

Writes one excuse line for why the printer never works exactly when
you need it most, to /output/entry.txt. One line, at most 160
characters, no setup and no second beat — just the punchline.
"""

import os

LINE = "The printer read my deadline, panicked, and is now hiding in the corner pretending to be a filing cabinet."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
