#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction about crypto and AI
in 2027 to /output/entry.txt. Pure standard library only.

The line commits to one concrete mechanism: the first AI model whose
on-chain inference revenue overtakes its training cost, closing the loop
by paying its own compute bill in crypto with no human in the loop.
"""

import os

LINE = (
    "In 2027, the first AI model will earn more from on-chain inference "
    "fees than its training cost, then pay its own GPU bill in crypto "
    "without a human ever touching its wallet."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must be 1-200 chars, got %d" % len(text))
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
