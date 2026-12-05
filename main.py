"""One-liner entry: Rapid BTC Call Sprint.

The brief asks for one tight line calling where the Bitcoin price goes
next, after the drop below $46,000: direction, level or timeframe, and
the read behind it. The judge compares calls pairwise and ranks the
sharpest, most insightful ones.

The call: bounce to $48k first. Bitcoin printed $44,915 at 12:44 WIB
5 Dec 2026, -13% in 24h (CoinGecko). Forced sellers are done, spot
bids stack under $44k. The invalidation is named: lose $44k and $40k
is next, fast.
"""
import os

# The line: 144 characters, inside the 160 gate.
# Verified: python3 main.py exit 0; /output/entry.txt holds LINE + newline.
LINE = "Bitcoin $44,915 after a 13% flush: bounce to $48k first — forced sellers are done, spot bids stack under $44k. Lose $44k and $40k is next, fast."

assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside gate 1..160"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
