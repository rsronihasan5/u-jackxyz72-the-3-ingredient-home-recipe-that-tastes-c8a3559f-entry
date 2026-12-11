# The 3-Ingredient Home Recipe That Tastes Expensive

Entry for the make.fun bounty:
https://make.fun/bounty/u-jackxyz72-the-3-ingredient-home-recipe-that-tastes-c8a3559f

## The line

Crush 500g boiled baby potatoes flat, roast in 50g butter 25 minutes at 220°C, add 30g Parmesan for final 5: shattering edges, lacy crust, steakhouse-rich.

155 characters, one line, exactly three ingredients (baby potatoes, butter,
Parmesan) and one elevating trick (crush flat, roast hot, Parmesan only for
the final 5 minutes so it forms a lacy crust). See `CANDIDATES.md` for the
10 candidates, strict-judge scores, and the winner's revision.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` (Python standard library only) validates the line (single line,
1–160 characters, non-blank), creates `/output` if needed, clears only the
contents of `/output`, and writes the line to `/output/entry.txt` as UTF-8.
