"""Regenerate Table 8 of PMC11525574 ("Proximity Verification of DER Model simulated data and real
user data") with NumPy's legacy random generator, and compare every cell with the paper.

Paper: Zeng M., Jin C. "Application of artistic design innovation in promoting rural cultural brand
construction." Scientific Reports 2024; 14: 26096. https://doi.org/10.1038/s41598-024-77657-3

The table is transcribed (as printed, 5 decimals) in table8.csv. The recipe below seeds NumPy's
legacy global generator once with 42 and draws six blocks of 15 uniform values, one per column,
in the table's column order. Each generated value, rounded to 5 decimals, must equal the printed
cell.

Run:  python replay.py      (needs only numpy; exits non-zero if any cell differs)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe ---------------------------------------------------------------
np.random.seed(42)
RECIPE = [   # (column, low, high): np.random.uniform(low, high, 15), drawn in this order
    ("MSE_Emo_Score", 0.01, 0.06),
    ("Pearson_Emo_Score", 0.85, 0.95),
    ("MSE_Lang_Freq", 0.01, 0.05),
    ("Pearson_Lang_Freq", 0.85, 0.95),
    ("MSE_Emo_Intensity", 0.02, 0.07),
    ("Pearson_Emo_Intensity", 0.83, 0.93),
]
GEN = {col: np.random.uniform(lo, hi, 15) for col, lo, hi in RECIPE}

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table8.csv", encoding="utf-8")))
assert len(rows) == 15, len(rows)
DECIMALS = 5
STEP = 10.0 ** -DECIMALS

out, n_ok, n_cells, per_col = [], 0, 0, {}
for i, r in enumerate(rows):
    rec = {"row": r["row"], "Country": r["Country"]}
    for col, lo, hi in RECIPE:
        text = r[col]
        assert len(text.split(".")[1]) == DECIMALS, text          # every cell printed with 5 decimals
        pub, gen = float(text), float(GEN[col][i])
        ok = abs(pub - gen) <= STEP / 2 and f"{gen:.{DECIMALS}f}" == text
        n_cells += 1
        n_ok += ok
        per_col.setdefault(col, [0, 0, 0.0])
        per_col[col][0] += ok
        per_col[col][1] += 1
        per_col[col][2] = max(per_col[col][2], abs(pub - gen))
        d = pub - gen
        rec[f"{col}_published"] = text
        rec[f"{col}_generated"] = repr(gen)
        rec[f"{col}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("np.random.seed(42); six np.random.uniform(low, high, 15) calls in column order")
print(f"{'column':<22} {'recipe':<22} {'positions':>9}  reproduced  max |published - generated|")
for k, (col, lo, hi) in enumerate(RECIPE):
    ok, n, dmax = per_col[col]
    print(f"{col:<22} {f'uniform({lo}, {hi})':<22} {f'{15 * k}-{15 * k + 14}':>9}  {ok:>4} of {n:<4}  {dmax:.2e}")
print("\nfirst row (China), published vs generated:")
for col, _, _ in RECIPE:
    print(f"  {col:<22} {out[0][col + '_published']}  {float(out[0][col + '_generated']):.10f}")
print(f"\n{n_ok} of {n_cells} Table 8 cells reproduced at the printed precision (5 decimals).")
sys.exit(0 if n_ok == n_cells else 1)
