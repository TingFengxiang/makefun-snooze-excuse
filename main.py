"""Write the entry text to /output/entry.txt for the judge."""
import os

ENTRY = "I wasn't snoozing; I was giving my dreams a chance to file an appeal."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
