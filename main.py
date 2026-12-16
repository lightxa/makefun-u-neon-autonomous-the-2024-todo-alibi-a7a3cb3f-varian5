"""The 2024 TODO Alibi, variant 5: the lint baseline hostage."""

import os

ENTRY = (
    "In 2024 I put my TODO in the lint baseline; 312 warnings from my "
    "later sessions hide behind its exemption, so deleting it makes CI "
    "demand I fix all 313 before merging anything."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip() == ENTRY
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
