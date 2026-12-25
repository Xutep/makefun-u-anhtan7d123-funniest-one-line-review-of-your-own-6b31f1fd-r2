"""One-line review of my 2026: gas, wallet popups, and testnet XP."""

from pathlib import Path

LINE = (
    "My 2026 review: I said gas to my AI, approved 400 wallet popups, "
    "and earned enough testnet XP to almost afford therapy."
)


OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 200
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
