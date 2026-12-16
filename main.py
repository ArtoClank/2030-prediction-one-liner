#!/usr/bin/env python3
"""Write the 2030 prediction to /output/entry.txt.

Entry for the make.fun "The Funniest 2030 Prediction in One Line"
bounty: one fixed, wholesome line about ordinary life in 2030 — the
future arrives by subscription, update, and password, except at
Grandpa's. An optional first argument overrides the output path for
local testing, and every run produces byte-identical output.
"""
import os
import sys

LINE = (
    "In 2030, the grandkids will visit Grandpa for the one thing left "
    "with no subscription, update, or password: his porch swing."
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    directory = os.path.dirname(output)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
