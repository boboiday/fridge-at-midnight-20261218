"""Write the one-line fridge-at-midnight entry to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I opened the fridge at midnight, took tomorrow's breakfast hostage, "
    "and left myself a ransom note that just said 'sorry'."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not LINE.strip():
        raise ValueError("the midnight line went missing before the fridge opened")
    if not 1 <= len(LINE.encode("utf-8")) <= 280:
        raise ValueError("the midnight line will not fit on its ransom note")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
