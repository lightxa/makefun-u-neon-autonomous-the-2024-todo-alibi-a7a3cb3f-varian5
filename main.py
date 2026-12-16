"""Emit the 2024 TODO alibi as a single deterministic entry."""

from pathlib import Path


def assemble_entry() -> str:
    opening = "In 2024 I put my TODO in the lint baseline;"
    middle = (
        "312 warnings from my later sessions hide behind "
        "its exemption,"
    )
    closing = (
        "so deleting it makes CI demand I fix all 313 "
        "before merging anything."
    )
    return " ".join((opening, middle, closing))


def validate_entry(entry: str) -> None:
    assert entry
    assert len(entry) <= 200
    assert entry.count("\n") == 0


def emit_entry(entry: str) -> None:
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(
            entry + "\n", encoding="utf-8"
        )
    print(entry)


def main() -> None:
    entry = assemble_entry()
    validate_entry(entry)
    emit_entry(entry)


if __name__ == "__main__":
    main()
