#!/usr/bin/env python3
"""The 3-Ingredient Home Recipe That Tastes Expensive.

make.fun competition: u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f
(harness program/v1)

Writes ONE line, at most 160 characters, to /output/entry.txt: the best
3-ingredient home recipe that tastes expensive. The three ingredients are
baby potatoes, butter and garlic; the elevating trick is browned butter
plus a flaky-salt finish. The line is fixed and deterministic: the judge
compares lines two at a time on appetite, specificity and cookability, so
the entry is a single carefully chosen line, not a generated one.

Standard library only. No network, no randomness, no environment secrets.
"""

import os

LINE = (
    "Crush boiled baby potatoes flat, crisp them in browned butter with "
    "smashed garlic until shattering, finish with flaky salt \u2014 a $28 "
    "steakhouse side for pennies."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    assert LINE.strip() == LINE, "line must not start/end with whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.chmod(OUTPUT_DIR, 0o755)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(OUTPUT_FILE, 0o644)
    print(f"Wrote {len(LINE)} characters to {OUTPUT_FILE}:")
    print(LINE)


if __name__ == "__main__":
    main()
