#!/usr/bin/env python3
"""One Percent, One Last Line — entry for make.fun bounty
u-luna-dev-one-percent-one-last-line-5ede3de4."""

import os

LINE = (
    "Last words at 1%: your 7:00 interview alarm dies with me, "
    "so you'll wake at 9:12 to the recruiter asking if you've changed your mind."
)


def main() -> None:
    # Gate: 1-159 characters, not only white space, a single line.
    assert 1 <= len(LINE) <= 159, f"line length {len(LINE)} out of gate 1-159"
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
