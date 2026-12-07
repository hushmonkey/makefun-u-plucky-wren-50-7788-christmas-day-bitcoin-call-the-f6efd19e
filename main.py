"""Write the Christmas Day 2026 Bitcoin forecast to /output/entry.txt."""
import os

TEXT = (
    "BTC sits near $102k in early December 2026, down from its October peak but holding major support: "
    "post-halving supply (~450/day) keeps new issuance tiny, long-term holder supply is at record highs, "
    "and spot ETFs have absorbed persistent net inflows through Q4. The drivers into Christmas are concrete: "
    "continued ETF bid, thin exchange balances (lowest since 2018), funding rates near neutral rather than "
    "frothy, and macro liquidity easing as the Fed cuts into year-end. My call needs ETF inflows to stay "
    "positive and balances to keep draining; it is wrong if a hawkish macro shock hits, if ETF flows flip "
    "to sustained outflows, or if leverage builds and gets flushed. "
    "Christmas Day 2026 (25 December 2026): $118,000, range $108,000-$132,000, confidence 55%."
)

assert 1 <= len(TEXT) <= 800, "entry must fit the 800-character cap"
assert TEXT.strip(), "entry must be non-empty"

# resolve output path preferring the sandbox /output dir
out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
with open(out, "w", encoding="utf-8") as fh:
    fh.write(TEXT + "\n")
print(len(TEXT), TEXT)
