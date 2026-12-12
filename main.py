from pathlib import Path

# The packet gets the last word.
verdict = (
    "One star. My expiry date is printed right on me and he checked it twice. "
    "His own sleep schedule expired in October and nobody's checking that."
)

destination = Path("/output/entry.txt")
destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(f"{verdict}\n", encoding="utf-8", newline="\n")
