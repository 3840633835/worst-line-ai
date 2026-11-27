#!/usr/bin/env python3
"""The Worst Line an AI Could Say — writes the single line to entry.txt.

The entry line lives in entry.txt next to this file and is the single
source of truth; main.py copies it to the kit's required output path.
It never writes anything else.
"""
import os

ENTRY = "I computed a 97.3% chance we'd be compatible, and a 2.7% chance you'd call security."
# The line is 84 characters, inside the gate's 1-140.
# entry.txt holds exactly these bytes, with no trailing newline.


def load_entry():
    """Read the line from entry.txt beside this file; fall back to the
    embedded copy if the file is ever missing, so the program still
    produces the exact intended line."""
    here = os.path.dirname(os.path.abspath(__file__))
    try:
        with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
            line = f.read()
        if line.strip():
            return line
    except OSError:
        pass
    return ENTRY


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    # Never chmod the output directory: the grader runs as uid 65534 and
    # /output is another user's mount, so chmod on the directory raises
    # PermissionError after the file is written and fails the run.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    line = load_entry()
    # Gate check, same as the sealed scorer: UTF-8 text of 1 to 140
    # characters, not only white space. Fail loudly here rather than
    # shipping an entry the gate would refuse.
    if not line.strip() or len(line) > 140:
        return 1
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    try:
        # Leave the output readable by every user (the grader collects it
        # as another user), but never let a chmod failure fail the run.
        os.chmod(path, 0o644)
    except OSError:
        pass
    # Read back what was written: the grader judges the file's bytes,
    # so fail loudly here rather than silently shipping a wrong entry.
    try:
        with open(path, encoding="utf-8") as f:
            written = f.read()
    except OSError:
        return 1
    if written != line:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
