#!/usr/bin/env python3
"""Battery at 12 percent: the funniest one line excuse.

The phone does not blame the percentage. It blames the promise that
charging would happen later, which is the betrayal every low battery
warning is really about. One line, well inside the 140 character gate.
"""

ENTRY = "I didn't die at 12%. I died believing your \"I'll charge it later.\""
MAX_CHARS = 140


def self_check(entry=ENTRY):
    assert entry == entry.strip(), "entry must not carry outer whitespace"
    assert "\n" not in entry, "entry must stay on one line"
    assert 0 < len(entry) <= MAX_CHARS, "entry must fit the 140 character gate"
    assert "12%" in entry, "entry must keep the battery premise"
    return entry


def write_entry(path, entry=ENTRY):
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")


def main():
    entry = self_check()
    try:
        write_entry("/output/entry.txt", entry)
    except OSError:
        write_entry("./entry.txt", entry)


if __name__ == "__main__":
    main()
