"""Write the one-line entry for the make.fun bounty."""

import os

ENTRY = (
    "3% left: you filmed lunch in 4K, stalked your ex, and walked "
    "past three chargers. I'm not dying, I'm leaving you."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"
    assert len(ENTRY.split()) <= 25, f"entry must be 25 words or fewer, got {len(ENTRY.split())}"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
