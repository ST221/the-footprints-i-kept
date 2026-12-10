"""The Moon reviews Earth in one line, written to entry.txt."""

import os
from pathlib import Path

MAX_CHARS = 140

REVIEW = (
    "Minus one star, since you stopped visiting: twice a day I wipe your "
    "footprints off the beach, but the ones you left on me, I kept."
)


def problems(line: str) -> list[str]:
    """Lists what would disqualify the review; empty means it may be entered."""
    found = []
    if not 1 <= len(line) <= MAX_CHARS:
        found.append(f"{len(line)} characters, limit {MAX_CHARS}")
    if line != " ".join(line.split()):
        found.append("more than one line, or stray white space")
    return found


def main() -> None:
    found = problems(REVIEW)
    if found:
        raise SystemExit("review refused: " + "; ".join(found))
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(REVIEW, encoding="utf-8")


if __name__ == "__main__":
    main()
