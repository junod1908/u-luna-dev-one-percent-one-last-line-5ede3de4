"""The Alarm Dies With Me.

A phone at 1% spends its last line on the consequence its owner
has not considered: the alarm that will not ring, and the interview
that will start without them.
"""

import os

# The single entry line: a dying phone, a missed alarm, a recruiter
# already calling. Kept within the 1..159 character limit.
LINE = "Last words at 1%: your 7:00 interview alarm dies with me, so you'll wake at 9:12 to the recruiter asking if you've changed your mind."


def main() -> None:
    """Validate the line and write it as the entry output."""
    assert 1 <= len(LINE) <= 159, f"line length {len(LINE)} outside 1..159"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
