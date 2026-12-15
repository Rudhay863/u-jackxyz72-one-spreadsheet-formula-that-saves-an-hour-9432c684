#!/usr/bin/env python3
"""Write the bounty entry text to /output/entry.txt."""

import os

ENTRY = """Audit 500 Invoice Lines in One Cell (Google Sheets)

WHEN TO USE: Checking qty x price on every invoice line takes an hour. Paste this once: only wrong lines appear, ready to dispute.

FORMULA (A:D=Item|Qty|Price|Charged, row 1 headers; paste in F2):
=IFERROR(FILTER(A2:D,ABS(D2:D-B2:B*C2:C)>0.005),"All rows match")

EXAMPLE
Item Qty Price Charged
Pens 10 1.20 12.00
Paper 4 5.00 21.00
Tape 3 2.00 6.00
Ink 2 9.50 18.00
Result in F2:
Paper 4 5.00 21.00
Ink 2 9.50 18.00
Pens/Tape exact, hidden. Paper over 1.00 (4x5=20); Ink under 1.00 (2x9.50=19).

ERROR CHECKLIST
- #VALUE!: text like "10 pcs" in a number cell; retype it plain.
- Every row listed: B=Qty, C=UNIT price, D=line total, not grand total/tax.
- "All rows match": invoice is clean, not an error.
- #REF!: spill blocked; clear F2:I below/right.
- Blank Charged flagged (counts 0): fill in or delete row.
- Rounding noise: 0.005 ignores half-cent rounding; use 0.01 for per-line rounding.
"""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        # Local fallback when /output is not writable.
        out_path = os.path.join(os.getcwd(), "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")


if __name__ == "__main__":
    main()
