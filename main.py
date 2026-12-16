import os

LINE = """Google Sheets: fill a whole column with ONE formula, never drag again.
=ARRAYFORMULA(IF(A2:A="","",B2:B*C2:C))
Put it in D2 only. Every row, including rows added next month, computes itself.

Example (A=Item, B=Qty, C=Price -> D=Total):
Pen   3  2  -> 6
Book  5  4  -> 20
(new row) 2  10 -> 20, no copy-paste

Use when: any per-row calculation over a growing list (totals, tax, full names) you would otherwise drag down 500 rows and forget on new rows.

Error checklist:
#REF! = something typed below D2 blocks the spill; clear D3:D.
Text numbers ('3 with an apostrophe) break the math: retype them or wrap with VALUE.
Blank A gives blank D (the IF guard); drop the guard and blanks show 0.
Comma vs semicolon: some locales need ; as the separator.
Excel: same idea, =IF(A2:A="","",B2:B*C2:C) spills natively, no ARRAYFORMULA."""

assert 1 <= len(LINE) <= 1000, len(LINE)
assert LINE.strip()

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
try:
    os.makedirs(out_dir, exist_ok=True)
except OSError:
    out_dir = "."
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE + "\n")
os.chmod(path, 0o644)
print(LINE)
