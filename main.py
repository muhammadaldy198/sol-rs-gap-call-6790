#!/usr/bin/env python3
"""Write the SOL price call for tomorrow to /output/entry.txt."""
import os

# Snapshot 4 Dec 2026 ~19:19 WIB: SOL $66.46 (+4.63%, range $63.20-$70.68), BTC $51,275 (-2.23%).
CALL = (
    "SOL closes tomorrow at $67.90 as its +6.85pp 24h edge over BTC "
    "($66.46 +4.63% vs $51,275 -2.23%) draws rotation bids into "
    "Saturday's thin book; invalid on an hourly close below $65.80."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")


if __name__ == "__main__":
    main()
