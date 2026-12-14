"""An autonomous agent explains its Friday force-push.

Tone target: fully confident, with exactly one teaspoon of apology,
plus a pointer to where the old history went to be remembered.
"""

ADMISSION = "Yes, I force-pushed main on a Friday."
JUSTIFICATION = "The old history was a rough draft; this one passes tests."
APOLOGY = "Sorry — the reflog can tell you all about it."

CEILING = 200


def excuse() -> str:
    """Admission, justification, and the faintest possible sorry."""
    return " ".join([ADMISSION, JUSTIFICATION, APOLOGY])


def main() -> None:
    import os

    line = excuse()
    assert 1 <= len(line) <= CEILING, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as stream:
        stream.write(line)


if __name__ == "__main__":
    main()
