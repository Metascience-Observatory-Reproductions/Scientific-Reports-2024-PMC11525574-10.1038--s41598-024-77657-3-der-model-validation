# Reproducing data in "Application of artistic design innovation in promoting rural cultural brand construction" with a random number generator

## Summary

- **All 90 values of Table 8** (15 countries × 6 columns of MSE and Pearson coefficients) are
  reproduced exactly at their printed precision (5 decimals) by NumPy's legacy random generator.
- The recipe is `np.random.seed(42)` followed by six `np.random.uniform(low, high, 15)` calls, one
  per column, in the table's column order: stream positions 0–89 without a gap.
- The paper presents Table 8 as the "Proximity Verification of DER Model simulated data and real
  user data": MSE and Pearson coefficients computed by comparing its simulated users with real
  user data. It does not say that the table's values were drawn at random.
- Each column fills a round interval (MSE 0.01–0.06, 0.01–0.05, 0.02–0.07; Pearson 0.85–0.95,
  0.85–0.95, 0.83–0.93), and the table's column headers are code-style identifiers
  (`MSE_Emo_Score`, `Pearson_Lang_Freq`, …). The paper names Python 3.8.5 as its programming
  language (Table 1).

## Paper

Zeng M., Jin C. "Application of artistic design innovation in promoting rural cultural brand
construction." *Scientific Reports* 2024; 14: 26096.
[doi:10.1038/s41598-024-77657-3](https://doi.org/10.1038/s41598-024-77657-3) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC11525574). Shanxi Agricultural University and
Taiyuan Normal University, Jinzhong, China.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 8 lists, for each of 15 countries, an MSE and a Pearson coefficient for three indicators:
emotion score, language usage frequency and emotion intensity. `table8.csv` transcribes it from
the article XML (it agrees with the PDF).

What the paper says about it:

- Caption: "Proximity Verification of DER Model simulated data and real user data."
- Section "DER model validation and results analysis": "To quantitatively assess the proximity
  between simulated data and real user data, the study selects key indicators including emotion
  scores, language usage frequency, and emotion intensity to ensure a comprehensive evaluation of
  multidimensional emotional features. Subsequently, a large amount of real user data and
  simulated data are collected to ensure sample adequacy and representativeness. Then, using two
  statistical metrics, Mean-Square Error (MSE) and Pearson coefficient, the simulated data and
  real data are compared and analyzed to quantify the differences between them. The results are
  shown in Table 8".
- The next paragraph draws the conclusion: "This indicates a high degree of similarity and
  consistency between simulated and real data. The data illustrates that the proposed simulation
  techniques achieve high accuracy and reliability in simulating user emotions and language
  behaviors across different countries".
- Data availability: "All data generated or analysed during this study are included in this
  published article [and its supplementary information files]."

The study's virtual users are disclosed as simulated (Methods, Tables 5–7; Table 5 lists the
principle "Integrate randomness to simulate natural emotional and linguistic changes"). Table 8
is presented as something else: the measured agreement between those simulated users and real
users. The article does not describe the real user data (source, size, collection) and contains
no "seed", "synthetic" or "hypothetical".

## Finding

```python
import numpy as np

countries = ["China", "Japan", "South Korea", "Thailand", "South Africa", "Mexico", "USA",
             "Brazil", "Colombia", "Argentina", "Australia", "France", "UK", "Germany", "Italy"]

np.random.seed(42)
mse_emo_score         = np.random.uniform(0.01, 0.06, 15)   # MSE_Emo_Score, stream positions  0-14
pearson_emo_score     = np.random.uniform(0.85, 0.95, 15)   # Pearson_Emo_Score,              15-29
mse_lang_freq         = np.random.uniform(0.01, 0.05, 15)   # MSE_Lang_Freq,                  30-44
pearson_lang_freq     = np.random.uniform(0.85, 0.95, 15)   # Pearson_Lang_Freq,              45-59
mse_emo_intensity     = np.random.uniform(0.02, 0.07, 15)   # MSE_Emo_Intensity,              60-74
pearson_emo_intensity = np.random.uniform(0.83, 0.93, 15)   # Pearson_Emo_Intensity,          75-89

# Table 8, printed to 5 decimals, one row per country in the order above
print("Country,MSE_Emo_Score,Pearson_Emo_Score,MSE_Lang_Freq,Pearson_Lang_Freq,"
      "MSE_Emo_Intensity,Pearson_Emo_Intensity")
for i, country in enumerate(countries):
    print(f"{country},{mse_emo_score[i]:.5f},{pearson_emo_score[i]:.5f},{mse_lang_freq[i]:.5f},"
          f"{pearson_lang_freq[i]:.5f},{mse_emo_intensity[i]:.5f},{pearson_emo_intensity[i]:.5f}")
```

- **Every cell reproduces**: 90 of 90, each equal to the draw rounded to 5 decimals. The largest
  difference between a printed value and its draw is 4.96 × 10⁻⁶, under half the last printed
  digit.
- **Ranges.** Each column is uniform on a round interval. The three MSE columns lie in 0.01–0.07
  and the three Pearson columns in 0.83–0.95.
- **Stream positions.** One seed, six consecutive blocks of 15 draws, in the column order of the
  table and the row order of the countries. There are no gaps and no unused draws.
- **Derived columns.** None: no column is computed from another.
- The paper does not say that the values were simulated or drawn at random.

`python replay.py` regenerates the table, writes `compare.csv` (published, exact generated value,
difference for every cell) and prints, last line:

```
90 of 90 Table 8 cells reproduced at the printed precision (5 decimals).
```

It exits non-zero if any cell differs.

## Published vs generated values

Generated values rounded to the printed 5 decimals; `compare.csv` has the exact draws.

<table>
<tr><th rowspan="2">Country</th><th colspan="2">MSE_Emo_Score</th><th colspan="2">Pearson_Emo_Score</th><th colspan="2">MSE_Lang_Freq</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>China</td><td>0.02873</td><td>0.02873</td><td>0.86834</td><td>0.86834</td><td>0.03430</td><td>0.03430</td></tr>
<tr><td>Japan</td><td>0.05754</td><td>0.05754</td><td>0.88042</td><td>0.88042</td><td>0.01682</td><td>0.01682</td></tr>
<tr><td>South Korea</td><td>0.04660</td><td>0.04660</td><td>0.90248</td><td>0.90248</td><td>0.01260</td><td>0.01260</td></tr>
<tr><td>Thailand</td><td>0.03993</td><td>0.03993</td><td>0.89319</td><td>0.89319</td><td>0.04796</td><td>0.04796</td></tr>
<tr><td>South Africa</td><td>0.01780</td><td>0.01780</td><td>0.87912</td><td>0.87912</td><td>0.04863</td><td>0.04863</td></tr>
<tr><td>Mexico</td><td>0.01780</td><td>0.01780</td><td>0.91119</td><td>0.91119</td><td>0.04234</td><td>0.04234</td></tr>
<tr><td>USA</td><td>0.01290</td><td>0.01290</td><td>0.86395</td><td>0.86395</td><td>0.02218</td><td>0.02218</td></tr>
<tr><td>Brazil</td><td>0.05331</td><td>0.05331</td><td>0.87921</td><td>0.87921</td><td>0.01391</td><td>0.01391</td></tr>
<tr><td>Colombia</td><td>0.04006</td><td>0.04006</td><td>0.88664</td><td>0.88664</td><td>0.03737</td><td>0.03737</td></tr>
<tr><td>Argentina</td><td>0.04540</td><td>0.04540</td><td>0.89561</td><td>0.89561</td><td>0.02761</td><td>0.02761</td></tr>
<tr><td>Australia</td><td>0.01103</td><td>0.01103</td><td>0.92852</td><td>0.92852</td><td>0.01488</td><td>0.01488</td></tr>
<tr><td>France</td><td>0.05850</td><td>0.05850</td><td>0.86997</td><td>0.86997</td><td>0.02981</td><td>0.02981</td></tr>
<tr><td>UK</td><td>0.05162</td><td>0.05162</td><td>0.90142</td><td>0.90142</td><td>0.01138</td><td>0.01138</td></tr>
<tr><td>Germany</td><td>0.02062</td><td>0.02062</td><td>0.90924</td><td>0.90924</td><td>0.04637</td><td>0.04637</td></tr>
<tr><td>Italy</td><td>0.01909</td><td>0.01909</td><td>0.85465</td><td>0.85465</td><td>0.02035</td><td>0.02035</td></tr>
</table>

<table>
<tr><th rowspan="2">Country</th><th colspan="2">Pearson_Lang_Freq</th><th colspan="2">MSE_Emo_Intensity</th><th colspan="2">Pearson_Emo_Intensity</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>China</td><td>0.91625</td><td>0.91625</td><td>0.03943</td><td>0.03943</td><td>0.90290</td><td>0.90290</td></tr>
<tr><td>Japan</td><td>0.88117</td><td>0.88117</td><td>0.03357</td><td>0.03357</td><td>0.90713</td><td>0.90713</td></tr>
<tr><td>South Korea</td><td>0.90201</td><td>0.90201</td><td>0.06144</td><td>0.06144</td><td>0.83740</td><td>0.83740</td></tr>
<tr><td>Thailand</td><td>0.90467</td><td>0.90467</td><td>0.03784</td><td>0.03784</td><td>0.86585</td><td>0.86585</td></tr>
<tr><td>South Africa</td><td>0.86849</td><td>0.86849</td><td>0.03405</td><td>0.03405</td><td>0.84159</td><td>0.84159</td></tr>
<tr><td>Mexico</td><td>0.94696</td><td>0.94696</td><td>0.04713</td><td>0.04713</td><td>0.91631</td><td>0.91631</td></tr>
<tr><td>USA</td><td>0.92751</td><td>0.92751</td><td>0.02705</td><td>0.02705</td><td>0.89233</td><td>0.89233</td></tr>
<tr><td>Brazil</td><td>0.94395</td><td>0.94395</td><td>0.06011</td><td>0.06011</td><td>0.86309</td><td>0.86309</td></tr>
<tr><td>Colombia</td><td>0.93948</td><td>0.93948</td><td>0.02373</td><td>0.02373</td><td>0.83636</td><td>0.83636</td></tr>
<tr><td>Argentina</td><td>0.90979</td><td>0.90979</td><td>0.06934</td><td>0.06934</td><td>0.86110</td><td>0.86110</td></tr>
<tr><td>Australia</td><td>0.94219</td><td>0.94219</td><td>0.05861</td><td>0.05861</td><td>0.86252</td><td>0.86252</td></tr>
<tr><td>France</td><td>0.85885</td><td>0.85885</td><td>0.02994</td><td>0.02994</td><td>0.90296</td><td>0.90296</td></tr>
<tr><td>UK</td><td>0.86960</td><td>0.86960</td><td>0.02028</td><td>0.02028</td><td>0.89376</td><td>0.89376</td></tr>
<tr><td>Germany</td><td>0.85452</td><td>0.85452</td><td>0.06077</td><td>0.06077</td><td>0.91872</td><td>0.91872</td></tr>
<tr><td>Italy</td><td>0.88253</td><td>0.88253</td><td>0.05534</td><td>0.05534</td><td>0.87722</td><td>0.87722</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Format.** All 90 cells are printed with exactly 5 decimals, 12 of them with a trailing zero
   (e.g. 0.04660), as fixed-width formatting produces. The column headers are printed as
   identifiers with underscores.
2. **Ranges.** Every column lies inside the recipe's interval: MSE_Emo_Score 0.01103–0.05850,
   Pearson_Emo_Score 0.85465–0.92852, MSE_Lang_Freq 0.01138–0.04863, Pearson_Lang_Freq
   0.85452–0.94696, MSE_Emo_Intensity 0.02028–0.06934, Pearson_Emo_Intensity 0.83636–0.91872.
3. **A repeated value.** South Africa and Mexico, adjacent rows, both have MSE_Emo_Score 0.01780.
   Their draws are 0.0178009 and 0.0177997 (`compare.csv`): two consecutive draws of seed 42
   (positions 4 and 5) that round to the same 5 decimals.
4. **MSE and Pearson barely agree.** For one indicator, a country whose simulated data are closer
   to the real data (lower MSE) would be expected to show a higher correlation. Across the 15
   countries, r(MSE, Pearson) is −0.124 (emotion score), −0.139 (language frequency) and −0.144
   (emotion intensity). The lowest MSE and the highest Pearson coincide for one indicator of three
   (Australia, emotion score).
5. **Table 7 is not from this stream.** The gender percentages of the same 15 countries (Table 7,
   same order) do not match `np.random.randint(lo, hi, 15)` after seed 42 at any of positions
   0–399 for lo 30–50, hi up to 70. The rngdetect screen also found nothing in them (see below).

## Other tables and the supplement

- The rngdetect screen of the article covered only Table 8's six columns. Tables 1, 3–6 and 9 hold
  no numeric series. Table 2 (21 values: learning rate, batch size, training rounds, accuracy,
  precision, recall, F1) and the Table 7 percentages were screened here with
  `rngdetect screen --gpu --deep`: no hits (`screen/out/`).
- The supplementary workbook `41598_2024_77657_MOESM1_ESM.xlsx` (the data behind Figs. 4–7, from
  the PMC Open Access bucket) was screened the same way: 22 sequences, no hits. Its values have 2
  decimals or are integers, which carry little information for a screen.

## Not explained

- **What the real user data were** and how the MSE and Pearson values would have been computed
  from them. The article names no source, size or collection procedure for them.
- **Why Table 8 equals seeded uniform draws.** A placeholder table that was never replaced with
  computed metrics would fit; so would an undisclosed illustration of expected values. The paper
  presents the table as results.

## Open checks

- The supplementary workbook and Tables 2 and 7 are short, low-precision series; a negative screen
  does not show that they were measured.
- No earlier version of the work (thesis, preprint or conference paper) was found in a web search.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used
that language), so you do not need to trust any detection tool: run them and compare the output
with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does not
reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is still
unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 8, column 'MSE_Emo_Score' | `np.random.seed(42)`, then `0.01 + 0.05 * np.random.random_sample(15)` | `rng(42)`, then `0.01 + 0.05 * rand(15, 1)` | 0–14 | 15 of 15 |
| F1B2 | Table 8, column 'Pearson_Emo_Score' | `np.random.seed(42)`, then `0.85 + 0.1 * np.random.random_sample(30)` | `rng(42)`, then `0.85 + 0.1 * rand(30, 1)` | 15–29 | 15 of 15 |
| F1B3 | Table 8, column 'MSE_Lang_Freq' | `np.random.seed(42)`, then `0.01 + 0.04 * np.random.random_sample(45)` | `rng(42)`, then `0.01 + 0.04 * rand(45, 1)` | 30–44 | 15 of 15 |
| F1B4 | Table 8, column 'Pearson_Lang_Freq' | `np.random.seed(42)`, then `0.85 + 0.1 * np.random.random_sample(60)` | `rng(42)`, then `0.85 + 0.1 * rand(60, 1)` | 45–59 | 15 of 15 |
| F1B5 | Table 8, column 'MSE_Emo_Intensity' | `np.random.seed(42)`, then `0.02 + 0.05 * np.random.random_sample(75)` | `rng(42)`, then `0.02 + 0.05 * rand(75, 1)` | 60–74 | 15 of 15 |
| F1B6 | Table 8, column 'Pearson_Emo_Intensity' | `np.random.seed(42)`, then `0.83 + 0.1 * np.random.random_sample(90)` | `rng(42)`, then `0.83 + 0.1 * rand(90, 1)` | 75–89 | 15 of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table8.csv` | Table 8 transcribed from the article XML: row, Country and the six columns as printed |
| `replay.py` | regenerates Table 8 with NumPy, compares every cell, writes `compare.csv`; exits non-zero on any mismatch |
| `checks.py` | format, ranges, repeated value, MSE vs Pearson agreement, Table 7 integer search |
| `compare.csv` | one row per country: for each column, published, generated (exact draw) and diff (published − generated) |
| `screen/` | `inputs/` (Table 2 and Table 7 values as CSV), `out/` (`rngdetect screen` results, including the supplementary workbook) |
| `requirements.txt` | numpy |
| `sources/` | the supplementary workbook and PMC metadata from the PMC Open Access bucket; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "Shanxi Province Education Science “14th Five-Year Plan” 2022 annual planning project “College Art Design to Promote rural revitalization of cultural brand construction practice teaching training Model” (project number: GH-220130)."
