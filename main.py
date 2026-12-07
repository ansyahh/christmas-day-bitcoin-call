#!/usr/bin/env python3
"""Christmas Day Bitcoin Call - make.fun entry.

Writes one short Bitcoin outlook, ending with a Christmas Day 2026
price call, to /output/entry.txt.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,600 on 7 December, rebounding 17% from Saturday's low near $40,800 "
    "\u2014 its weakest since January 2024 \u2014 after a 37% slide in 30 days. "
    "The sell-off was driven by fears that quantum computing could break Bitcoin's cryptography; "
    "those fears eased as AI firms played them down, and the market now waits on this week's FOMC decision. "
    "The April 2024 halving still caps new supply at 3.125 BTC per block, and US spot ETFs, "
    "which have absorbed tens of billions since January 2024, remain the swing buyer. "
    "Call: $54,000 on Christmas Day, range $46,000\u2013$60,000, confidence 50%. "
    "Wrong if: BTC closes a day below $42,000, or the Fed surprises hawkish and ETF flows turn "
    "to net outflows for two straight weeks."
)


def main() -> None:
    if not ENTRY or not ENTRY.strip():
        raise SystemExit("entry text is empty")
    if len(ENTRY) > 800:
        raise SystemExit("entry text is %d characters, over the 800 limit" % len(ENTRY))
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry text must be a single block of text")
    # The bounty requires a concrete Christmas Day price call: one headline
    # price, a range, and a stated confidence. Refuse to write an entry that
    # hedges its way out of committing to all three.
    for marker in ("Call: $", "range $", "confidence "):
        if marker not in ENTRY:
            raise SystemExit("entry text is missing required call element: %s" % marker)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    # Read back what was written and confirm it is exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        raise SystemExit("entry.txt does not match the entry text")


if __name__ == "__main__":
    main()
