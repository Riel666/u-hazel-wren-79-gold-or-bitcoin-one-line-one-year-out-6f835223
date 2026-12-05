#!/usr/bin/env python3
"""Write one line of plain text to /output/entry.txt.

The line picks Bitcoin as the better store of value a year from today: gold's mines add roughly 2% new supply a year while Bitcoin's supply is capped at 21 million, so in a year of falling real yields the younger scarcity wins — drawdowns and all.

125 characters, inside the competition gate of 1-140 characters, plain
UTF-8 text, single line, no trailing newline. Python 3, standard library
only, no network.
"""

import os

LINE = """Gold has 5,000 years; Bitcoin has 21M coins — in a year of falling real yields, the younger scarcity wins, drawdowns and all."""

# The entry line, byte for byte: no trailing newline, nothing added or cut.


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
