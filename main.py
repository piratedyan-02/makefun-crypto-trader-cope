#!/usr/bin/env python3
"""Write one trader-cope sentence to /output/entry.txt.

Entry for the make.fun bounty "One-Sentence Crypto Trader Cope of the Year"
($2.30, https://make.fun/bounty/u-bryanphan-one-sentence-crypto-trader-cope-of-the-e06ee9ce),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: one sharp, relatable sentence a
trader tells themselves five minutes after buying the exact top, judged on
dry wit and realism. The cope is the classic one: the top-buyer instantly
rebrands as a long-term investor.
"""

import os
from pathlib import Path

LINE = "Five minutes ago I was a genius. Now I am a long-term investor."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
