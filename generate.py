"""Contest entry for "BTC Tomorrow: The Sharpest One-Line Call".

A single sentence of at most 160 characters: an exact BTC/USD closing
price for tomorrow and the one catalyst that gets it there, with an
unambiguous direction and no hedging. Price call refreshed 2026-12-11
against live spot (~$46,950 after a 6% post-CPI drop through $48,000).
Writes the entry line to /output/entry.txt (UTF-8, newline-terminated).
"""

import os

LINE = "BTC closes tomorrow lower at $45,850 as post-CPI risk-off selling and December expiry hedging keep every bounce sold below $48,000."
OUTPUT_PATH = "/output/entry.txt"

# Contest rule: a single sentence of at most 160 characters.
assert len(LINE) <= 160, f"entry is {len(LINE)} characters, limit is 160"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
