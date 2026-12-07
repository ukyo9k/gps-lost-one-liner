"""Write the GPS one-liner to /output/entry.txt.

Original line, written for make.fun's "The GPS Has No Idea Where You
Are" bounty: a GPS unit, calm and cheerful, announcing arrival at a
destination that is very clearly not the destination.
"""

import os

LINE = (
    "You have arrived at your destination \u2014 a field. "
    "I have decided this field is your destination now."
)


def main() -> None:
    # Gate check, mirroring the bounty rules: 1-200 chars, one line.
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars"
    assert "\n" not in text, "line must be a single line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
