#!/usr/bin/env python3
"""The One Percent Excuse — the laptop's excuse for dying at 1%.

Writes exactly one line to /output/entry.txt: the laptop speaking in
its own voice about lingering at one percent instead of dying.
"""
import os

LINE = "I've been at 1% for 40 minutes. Relax. I'm dramatic, not dead."

def validate(line):
    """Gate check: 1-200 chars, not only whitespace, exactly one line."""
    assert isinstance(line, str), "entry must be text"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    assert line.strip(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    return True


def verify_written(path, expected):
    """Read the file back and confirm it holds exactly the entry."""
    with open(path, "r", encoding="utf-8") as f:
        actual = f.read()
    assert actual == expected, "written entry does not match the line"
    return True


def main():
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_written(path, LINE)
    print(f"wrote {len(LINE)} chars to {path}")

if __name__ == "__main__":
    main()
