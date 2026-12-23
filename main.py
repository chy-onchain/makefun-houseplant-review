"""Write the houseplant performance review to entry.txt.

The basil scores its owner on consistency: watered for guests,
forgotten through deadlines, then flooded in apology.
"""

from pathlib import Path

ENTRY = (
    "Review from the basil on your sill: watered for guests, forgotten "
    "through deadlines, then flooded in apology — inconsistent care, "
    "sincere remorse, 2.8/5; promotion to plant parent denied."
)
MAX_CHARS = 200


def main() -> None:
    assert chr(10) not in ENTRY, "entry must be exactly one line"
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, limit {MAX_CHARS}"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + chr(10), encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
