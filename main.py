import os

REVIEW = (
    "One star. My expiry date is printed right on me and he checked it twice. "
    "His own sleep schedule expired in October and nobody's checking that."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
