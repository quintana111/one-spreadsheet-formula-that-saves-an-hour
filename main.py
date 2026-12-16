#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour.

Deterministically writes the entry text to /output/entry.txt (or the
path resolved per the make.fun harness contract). Python 3.13, stdlib
only, no network, no input files.
"""

import os
import sys
from pathlib import Path

ENTRY = """One Formula That Saves an Hour

The formula (Google Sheets, paste into any empty cell):
=QUERY(A1:B,"select A, sum(B) where A<>'' group by A order by sum(B) desc limit 3 label A 'Product', sum(B) 'Total'",1)

Example input (A:B, row 1 is headers):
Product | Amount
Notebook | 12000
Pen | 3000
Notebook | 8000
Mug | 15000
Pen | 7000
Mug | 4000

Result:
Product | Total
Notebook | 20000
Mug | 19000
Pen | 10000

When to use: whenever a raw log keeps growing and you need a live top-3 total without rebuilding a pivot table or dragging SUMIFs down hundreds of rows.

Error checklist:
- Wrong range: the formula reads A1:B. If your log lives elsewhere, change A1:B and keep the trailing ,1 (row 1 holds the headers).
- Text where numbers belong: amounts stored as text are skipped by sum(). Select the Amount column, Format > Number, then re-enter the values.
- Empty product cells: blank products are excluded by where A<>''. A blank that should count means a missing product name — fill it in.
"""


def resolve_output_path(argv):
    """Resolve the output path in the harness order."""
    env_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if env_dir:
        return Path(env_dir) / "entry.txt"
    output_path = (os.environ.get("OUTPUT_PATH") or "").strip()
    if output_path:
        return Path(output_path)
    if len(argv) > 2 and argv[2]:
        arg = argv[2].strip()
        if arg.endswith(".txt"):
            return Path(arg)
        return Path(arg) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv):
    # argv[1], if present, is an input dir passed by the grader.
    # This entry needs no input, so it is ignored.
    out = resolve_output_path(argv)
    text = ENTRY.rstrip("\n") + "\n"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
