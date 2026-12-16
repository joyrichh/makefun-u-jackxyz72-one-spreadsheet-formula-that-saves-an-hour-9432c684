"""One formula, filed neatly into entry.txt for the judge."""

import os
from pathlib import Path


# The formula is the product; everything after it is the manual.
SHEET_CARD = '''Google Sheets — clean, dedupe and sort a messy text list in one cell. Paste in B2:
=LET(t,MAP(FILTER(A2:A,A2:A<>""),LAMBDA(x,TRIM(x))),SORT(UNIQUE(FILTER(t,t<>""))))
How: FILTER drops blanks, TRIM cleans cells, second FILTER drops spaces-only cells, UNIQUE dedupes, SORT A-Z.
Example (A2:A6 -> B2:B4):
"pear "  -> apple
apple    -> banana
pear     -> pear
(blank)
" banana"
When to use: a pasted column of names, emails or tags needs blanks and duplicates gone and A-Z order, updated live as A grows — no copy, delete, sort by hand.
Error checklist:
- #REF! spill blocked: clear everything below/right of B2; never paste it inside column A.
- Header in the output: start at A2, not A1, or the header sorts in as data.
- All-blank column gives #N/A: FILTER found nothing; that is the signal, not a bug.
- Numbers become text after TRIM, and "001" will not dedupe against 1: use this on text lists, or convert numbers first with VALUE.
- Locale uses semicolons: swap every comma in the formula for ;'''


def spill_the_card():
    sheet_dir = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    sheet_dir.mkdir(parents=True, exist_ok=True)
    rendered = SHEET_CARD + "\n"
    assert len(rendered) <= 1000, "spreadsheet entry busts its character gate"
    (sheet_dir / "entry.txt").write_text(rendered, encoding="utf-8")
    return rendered


if __name__ == "__main__":
    output = spill_the_card()
    print(f"formula card spilled: {len(output)} chars")
