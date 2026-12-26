"""Write the battery's one-line excuse for dying at 12 percent.

Joke logic: the first sentence denies the obvious cause, then the repeat
of "died" twists the cause from lost charge to misplaced trust. The owner's
own quoted promise, "I'll charge it later", lands last as the punchline,
so the battery sounds betrayed rather than merely empty.
"""

from pathlib import Path

ENTRY = 'I didn\'t die at 12%. I died believing your "I\'ll charge it later."'


def self_check(text: str) -> None:
    """Assert the gate shape and the joke's required cues."""
    assert text.strip(), "entry must not be blank"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert 1 <= len(text) <= 140, "entry must be 1 to 140 characters"
    lowered = text.lower()
    for cue in ("12%", "die", "died", "charge it later"):
        assert cue in lowered, f"missing cue: {cue}"


def main() -> None:
    self_check(ENTRY)
    primary = Path("/output/entry.txt")
    if primary.parent.is_dir():
        try:
            primary.write_text(ENTRY, encoding="utf-8")
            return
        except OSError:
            pass
    Path("./entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
