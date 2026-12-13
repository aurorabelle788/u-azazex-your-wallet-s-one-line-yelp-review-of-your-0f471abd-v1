"""Your Wallet's One-Line Yelp Review of Your Spending.

Writes a single line (at most 199 characters) to /output/entry.txt,
or to $OUTPUT_PATH when that environment variable is set.
"""

import os

LINE = (
    "★★☆☆☆ Ambience: six tired years in his back pocket. Service: tapped "
    "awake at 2 a.m. for $38 'CEO' socks; $13.99 Spanish app stuck on "
    "'hola' since April. Fond of him, but I'm fluent in disappointment."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
