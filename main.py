#!/usr/bin/env python3
"""One-line Yelp review by a game character, reviewing the player.

Round 2: the cutscene skipper. He had no time for a funeral,
but twenty minutes for soup lore.
"""

import os

LINE = (
    "★☆☆☆☆ Skipped my mother's funeral cutscene, then spent 20 minutes "
    "reading a lore book about soup. I have questions he will never hear, "
    "because he skipped those too."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 199 characters, not only white space.
    assert 1 <= len(LINE) <= 199 and LINE.strip(), len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
