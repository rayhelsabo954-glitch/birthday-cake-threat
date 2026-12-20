#!/usr/bin/env python3
"""Birthday excuse: write one funny line to entry.txt.

The narrator was on the way with the cake, ate the word "Happy" off it
at a red light, and turned around rather than arrive with a cake that
just said "Birthday", which felt like a threat.
"""
import os

LINE = (
    "I was on my way with your cake, ate the 'Happy' off it at a red light, "
    "and arriving with a cake that just said 'Birthday' felt like a threat, "
    "so I turned around."
)


def main():
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} characters")
    print(LINE)


if __name__ == "__main__":
    main()
