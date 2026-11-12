"""Checks on Table 8 of PMC11525574 that need no random-number generator (except item 6, which
searches NumPy's integer generator for Table 7's gender percentages).

1. How the table is printed: column names, decimals.
2. Ranges of each column, against the uniform ranges of the recipe in replay.py.
3. Repeated values.
4. Column means against the midpoints of those ranges.
5. Agreement between the MSE and the Pearson column of each indicator.
6. Table 7 (gender percentages of the same 15 countries) against np.random.randint after seed 42.

Run:  python checks.py      (numpy only)
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table8.csv", encoding="utf-8")))
COLS = ["MSE_Emo_Score", "Pearson_Emo_Score", "MSE_Lang_Freq", "Pearson_Lang_Freq",
        "MSE_Emo_Intensity", "Pearson_Emo_Intensity"]
RANGES = {"MSE_Emo_Score": (0.01, 0.06), "Pearson_Emo_Score": (0.85, 0.95),
          "MSE_Lang_Freq": (0.01, 0.05), "Pearson_Lang_Freq": (0.85, 0.95),
          "MSE_Emo_Intensity": (0.02, 0.07), "Pearson_Emo_Intensity": (0.83, 0.93)}
X = {c: np.array([float(r[c]) for r in rows]) for c in COLS}
countries = [r["Country"] for r in rows]

print("1. Format")
decs = {len(r[c].split(".")[1]) for r in rows for c in COLS}
trailing0 = sum(r[c].endswith("0") for r in rows for c in COLS)
print(f"   {len(rows)} countries x {len(COLS)} columns = {len(rows) * len(COLS)} cells; decimals printed: {sorted(decs)}")
print(f"   {trailing0} cells end in a printed trailing zero (e.g. {rows[2]['MSE_Emo_Score']}), as fixed-width formatting gives")
print(f"   column names as printed: {', '.join(COLS)}")

print("\n2. Ranges (published min-max against the recipe's uniform range)")
for c in COLS:
    lo, hi = RANGES[c]
    inside = bool(((X[c] >= lo) & (X[c] <= hi)).all())
    print(f"   {c:<22} {X[c].min():.5f}-{X[c].max():.5f}   recipe [{lo}, {hi})   all inside: {inside}")
mse = np.concatenate([X[c] for c in COLS if c.startswith("MSE")])
pr = np.concatenate([X[c] for c in COLS if c.startswith("Pearson")])
print(f"   all 45 MSE values: {mse.min():.5f}-{mse.max():.5f}; all 45 Pearson values: {pr.min():.5f}-{pr.max():.5f}")

print("\n3. Repeated values")
for c in COLS:
    vals, counts = np.unique([r[c] for r in rows], return_counts=True)
    for v, k in zip(vals, counts):
        if k > 1:
            who = [countries[i] for i, r in enumerate(rows) if r[c] == v]
            print(f"   {c}: {v} appears {k} times ({', '.join(who)}, adjacent rows)")

print("\n4. Column means against the midpoints of the recipe ranges")
for c in COLS:
    lo, hi = RANGES[c]
    print(f"   {c:<22} mean {X[c].mean():.5f}   midpoint {(lo + hi) / 2:.3f}   SD {X[c].std(ddof=1):.5f}"
          f"   (uniform SD {(hi - lo) / np.sqrt(12):.5f})")

print("\n5. MSE against Pearson for the same indicator, across the 15 countries")
for ind in ("Emo_Score", "Lang_Freq", "Emo_Intensity"):
    a, b = X["MSE_" + ind], X["Pearson_" + ind]
    r = np.corrcoef(a, b)[0, 1]
    best_mse, best_r = countries[int(a.argmin())], countries[int(b.argmax())]
    print(f"   {ind:<14} r(MSE, Pearson) = {r:+.3f}   lowest MSE: {best_mse:<10} highest Pearson: {best_r}")

print("\n6. Table 7 'Gender distribution' (Female %), the same 15 countries in the same order")
t7 = list(csv.DictReader(open(HERE / "screen" / "inputs" / "table7_gender_percent.csv", encoding="utf-8")))
assert [r["Country"] for r in t7] == countries
fem = [int(r["Female_pct"]) for r in t7]
print(f"   Female %: {fem}")
hits = []
for skip in range(0, 400):
    for lo in range(30, 51):
        for hi in range(lo + 1, 71):
            rs = np.random.RandomState(42)
            if skip:
                rs.random_sample(skip)
            if rs.randint(lo, hi, 15).tolist() == fem:
                hits.append((skip, lo, hi))
print(f"   np.random.seed(42), k uniform draws (k = 0-399), then randint(lo, hi, 15) for lo 30-50, hi up to 70:"
      f" {len(hits)} matches")
print("   (Table 7 and the supplementary workbook were also screened with rngdetect: no hits, see screen/)")
