import os
TEXT = """This month's Sales total, no pivot table:
=SUMIFS(C:C,A:A,">="&DATE(YEAR(TODAY()),MONTH(TODAY()),1),A:A,"<="&EOMONTH(TODAY(),0),B:B,"Sales")
Example (A Date | B Type | C Amount):
2026-12-02 | Sales | 120
2026-12-09 | Refund | 30
2026-12-20 | Sales | 80
2026-11-30 | Sales | 999
Result in December: 200
Use it for: month-end totals that update themselves as rows are added.
Traps: dates stored as text never match (retype as real dates); B must spell Sales exactly, no trailing space; blanks in C count as 0, text amounts are ignored; whole-column ranges include header text safely, but a stray total row below your data will be counted twice."""
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
# Revision: whole-column ranges keep new rows included automatically.
