"""Entry program: writes the judged text to /output/entry.txt, assembled line by line; bytes unchanged."""
from pathlib import Path

LINES = ["I wasn't snoozing; I was giving my dreams a chance to file an appeal."]


def entry_text():
    return "\n".join(LINES) + "\n"


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
