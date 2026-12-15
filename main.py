"""Write one smug 5 a.m. alarm-clock text to /output/entry.txt."""

import os

ENTRY = "5 a.m. I told the cold floor you were coming, and it practiced all night."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.endswith("."), "entry must end with a period"
    assert ENTRY == ENTRY.strip() and "\r" not in ENTRY, "entry must be one clean line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
