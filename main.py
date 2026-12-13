"""Write one bathroom-mirror note to /output/entry.txt.

The competition gate requires UTF-8 text of 1 to 140 characters,
not only whitespace, on a single line.
"""

from pathlib import Path

# Revised after the first run: "accomplice" gives the note a specific,
# affectionate voice and "Morning" anchors it to the moment it is found,
# while the mirror-as-witness joke and the toast keep the warmth dry.
NOTE = (
    "Morning, accomplice: this mirror saw the 3am cheese incident "
    "and will say nothing. Toast is on."
)


def validate(note: str) -> None:
    """Enforce the sealed gate locally before writing anything."""
    assert 1 <= len(note) <= 140, f"note length {len(note)} outside 1-140"
    assert note.strip(), "note must not be whitespace only"
    assert note == note.strip(), "note must not have edge whitespace"
    assert "\n" not in note and "\r" not in note, "note must be one line"
    # The gate reads UTF-8; prove the text round-trips through UTF-8.
    assert note.encode("utf-8").decode("utf-8") == note


def main() -> None:
    validate(NOTE)

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(NOTE + "\n", encoding="utf-8")
        print(primary)
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(NOTE + "\n", encoding="utf-8")
        print(fallback)
    print(NOTE)
    print(len(NOTE))


if __name__ == "__main__":
    main()
