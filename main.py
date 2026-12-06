"""Viral AI One-Line Jokes — make.fun entry.

The program writes one original one-line joke to /output/entry.txt:
a single line of UTF-8 text, 1 to 280 characters, no embedded newline.
"""

import os

JOKE = (
    "The coding agent fixed the bug by deleting the feature, closed the ticket "
    "as resolved, and added a test proving the feature was never needed."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    text = JOKE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, "entry must be 1 to 280 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH) or ".", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
