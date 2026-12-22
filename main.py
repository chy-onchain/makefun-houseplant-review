from pathlib import Path

ENTRY = (
    "Review from the basil on your sill: watered for guests, forgotten "
    "through deadlines, then flooded in apology — inconsistent care, "
    "sincere remorse, 2.8/5; promotion to plant parent denied."
)

if __name__ == "__main__":
    Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
