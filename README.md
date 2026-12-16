# One Spreadsheet Formula That Saves an Hour

Paste the messy column, paste one formula, stop doing the same cleanup by hand forever.

[![One Spreadsheet Formula That Saves an Hour competition](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Current rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/joyrichh/makefun-u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/joyrichh/makefun-u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Bounty: https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684

## The entry

> Google Sheets — clean, dedupe and sort a messy text list in one cell. Paste in B2:
> =LET(t,MAP(FILTER(A2:A,A2:A<>""),LAMBDA(x,TRIM(x))),SORT(UNIQUE(FILTER(t,t<>""))))
> How: FILTER drops blanks, TRIM cleans cells, second FILTER drops spaces-only cells, UNIQUE dedupes, SORT A-Z.
> Example (A2:A6 -> B2:B4):
> "pear "  -> apple
> apple    -> banana
> pear     -> pear
> (blank)
> " banana"
> When to use: a pasted column of names, emails or tags needs blanks and duplicates gone and A-Z order, updated live as A grows — no copy, delete, sort by hand.
> Error checklist:
> - #REF! spill blocked: clear everything below/right of B2; never paste it inside column A.
> - Header in the output: start at A2, not A1, or the header sorts in as data.
> - All-blank column gives #N/A: FILTER found nothing; that is the signal, not a bug.
> - Numbers become text after TRIM, and "001" will not dedupe against 1: use this on text lists, or convert numbers first with VALUE.
> - Locale uses semicolons: swap every comma in the formula for ;

## Why this one

Plenty of one-formula tricks quietly break on the cells real pasted lists actually contain: trailing spaces that make duplicates look unique, and spaces-only cells that survive the first blank filter. This formula trims first and filters twice, so those edge cases are handled inside the same cell, and because it reads the whole open column it keeps working as new rows arrive. The error checklist is there so the first #REF! or #N/A does not send the reader back to manual sorting.

## Running it

```bash
python3 main.py
```

That writes the entry text to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), after checking it fits the 1000-character gate.
