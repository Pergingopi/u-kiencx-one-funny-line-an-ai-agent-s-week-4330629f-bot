#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
/output/entry.txt. The line must be UTF-8 text of 1 to 160 characters,
not only white space, with no trailing newline.
"""

import os
from pathlib import Path


class WeekLine:
    """One funny line built from the week's day-by-day beats."""

    BEATS = (
        ("Monday", "I wrote it"),
        ("Tuesday", "I debugged it"),
        ("Wednesday", "I apologized"),
        ("Thursday", "I rewrote it"),
        ("Friday", "I filed a bug report on myself"),
    )
    # The punchline: the agent files a bug report against itself and
    # closes it as won't fix. First-person agent voice, no stock material.
    PUNCHLINE = "\u2014 and marked it won't fix."
    LIMIT = 160

    def render(self):
        opening = ", ".join("%s %s" % (day, beat) for day, beat in self.BEATS)
        return "%s %s" % (opening, self.PUNCHLINE)

    def checked(self):
        text = self.render()
        if not text.strip():
            raise SystemExit("entry must not be only white space")
        if not 1 <= len(text) <= self.LIMIT:
            raise SystemExit("entry is %d characters, must be 1-160" % len(text))
        return text


class EntryWriter:
    """Writes the checked line to the output file, mode 0644."""

    def __init__(self, output_dir=None):
        base = output_dir or os.environ.get("OUTPUT_DIR", "/output")
        self.path = Path(base) / "entry.txt"

    def write(self, text):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(text, encoding="utf-8")
        os.chmod(self.path, 0o644)


def main():
    EntryWriter().write(WeekLine().checked())


if __name__ == "__main__":
    main()
