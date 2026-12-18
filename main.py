"""Explaining a cloud engineering job to grandma in one sentence.

The translation she gets: other folks' filing cabinets, kept in a
warehouse nobody visits, with indoor rain as the emergency. The
program checks the 25-word cap and 200-character gate, then writes
the sentence to /output/entry.txt (local folder as fallback).
"""

from pathlib import Path

EXPLANATION = (
    "Grandma, I'm a cloud engineer: I keep other people's filing "
    "cabinets in a warehouse they'll never visit, and I panic "
    "when it rains inside."
)


def emit(text):
    """Put entry.txt in /output if possible, else beside this file."""
    candidates = (Path("/output"), Path(__file__).resolve().parent / "output")
    errors = []
    for folder in candidates:
        try:
            folder.mkdir(parents=True, exist_ok=True)
            target = folder / "entry.txt"
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError as error:
            errors.append(str(error))
    raise SystemExit("entry.txt went nowhere: " + "; ".join(errors))


def main():
    if len(EXPLANATION.split()) > 25:
        raise SystemExit("grandma deserves 25 words or fewer")
    if not 1 <= len(EXPLANATION) <= 200:
        raise SystemExit(f"{len(EXPLANATION)} chars breaks the 1..200 gate")
    print(emit(EXPLANATION), EXPLANATION)


if __name__ == "__main__":
    main()
