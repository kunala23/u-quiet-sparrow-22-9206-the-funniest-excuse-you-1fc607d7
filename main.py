"""Write the one-line oversleeping excuse for the make.fun entry."""

import os

ENTRY = (
    "I woke at seven sharp, applauded my discipline, "
    "and rewarded it with a two-hour nap."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
