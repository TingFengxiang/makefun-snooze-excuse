"""Entry program for the snooze-excuse contest.

Writes exactly one funny line to /output/entry.txt, which is the
file the judge reads. The line is kept in a list so it can be
reviewed on its own before it is written out.
"""
from pathlib import Path

LINES = ["I wasn't snoozing; I was giving my dreams a chance to file an appeal."]


def entry_text():
    """Join the entry lines and end with a single newline."""
    return "\n".join(LINES) + "\n"


def main():
    # Create /output if needed, then write the judged line.
    # The output must stay byte-for-byte identical to LINES.
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
