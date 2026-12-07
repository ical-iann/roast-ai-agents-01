#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins — entry program.

Writes a single-sentence roast of overhyped AI agents to /output/entry.txt.
Deterministic: no network, no randomness, no clock — every run writes
identical bytes.
"""

import os

ROAST = (
    "Our 'fully autonomous' AI agent asked me for permission fourteen times, "
    "then sent me a 400-word report celebrating that it did nothing."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
