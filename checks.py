"""Consistency checks on Table 8 (panel a) that need no random-number generator, except check 1
which only re-applies the recipe from replay.py to compare rounding rules.

Run:  python checks.py
"""

import csv
import json
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table8.csv", encoding="utf-8")))
col = lambda name: np.array([float(r[name]) for r in rows])
rt1, d1, a1, rt2, d2, a2 = (col(c) for c in ("rt1", "delta1", "ANN prediction 1", "rt2", "delta2", "ANN prediction 2"))

# same recipe as replay.py
rs = np.random.RandomState(5489)
rs.random_sample(3880)
G = {"rt1": 10 * rs.random_sample(10), "delta1": 20 * rs.random_sample(10),
     "rt2": 10 * rs.random_sample(10), "delta2": 20 * rs.random_sample(10)}
P = {"rt1": rt1, "delta1": d1, "rt2": rt2, "delta2": d2}
NOT_CLAIMED = {("rt2", a) for a in range(6, 11)} | {("delta2", 5), ("delta2", 7)}
claimed = [(c, i) for c in G for i in range(10) if (c, i + 1) not in NOT_CLAIMED]


def spearman(a, b):
    rk = lambda x: np.argsort(np.argsort(x))
    return float(np.corrcoef(rk(a), rk(b))[0, 1])


print("1. Rounding rule on the 33 claimed cells (published vs the generated draw, 2 decimals)")
fl = sum(int(np.floor(G[c][i] * 100 + 1e-9)) == round(P[c][i] * 100) for c, i in claimed)
rd = sum(int(np.round(G[c][i] * 100)) == round(P[c][i] * 100) for c, i in claimed)
print(f"   floor (cut off after 2 decimals): {fl} of {len(claimed)}; round to nearest: {rd} of {len(claimed)}")

print("2. rt2, attempts 6-10, against rt1 and against the draws at those stream positions")
same = int(np.sum(rt2[5:] == rt1[5:]))
print(f"   printed rt2 = printed rt1 in {same} of 5 cells: {rt2[5:].tolist()} vs {rt1[5:].tolist()}")
g5 = np.floor(G["rt2"][5:] * 100 + 1e-9) / 100
print(f"   the draws at stream positions 3905-3909 would print as {g5.tolist()}; equal to the printed rt2 in "
      f"{int(np.sum(g5 == rt2[5:]))} of 5")
print(f"   delta2, attempts 6-10 (printed {d2[5:].tolist()}) are not repeats of delta1 ({d1[5:].tolist()})")

print("3. The two delta2 cells that do not reproduce")
for i in (4, 6):
    g = float(G["delta2"][i])
    print(f"   attempt {i + 1}: printed {d2[i]}, generated {g!r} (floor {np.floor(g * 100) / 100}, round {round(g, 2)}); "
          f"the other 8 delta2 cells equal floor(generated)")

print("4. Value ranges: Table 8 against Tables 2 and 6, the tables of collected records (Table 2: 5 records, Table 6: 10 records of one subject)")
t2 = list(csv.DictReader(open(HERE / "screen" / "table2_for_screen.csv")))
t6 = list(csv.DictReader(open(HERE / "screen" / "table6_for_screen.csv")))
rt_obs = np.array([float(r["rt"]) for r in t2 + t6])
d_obs = np.array([float(r["delta"]) for r in t2 + t6])
rt8 = np.r_[rt1, rt2]
d8 = np.r_[d1, d2]
print(f"   Tables 2 and 6 (n=15): rt {rt_obs.min():.3f}-{rt_obs.max():.3f} s, delta {d_obs.min():.3f}-{d_obs.max():.1f}")
print(f"   Table 8 (n=20): rt {rt8.min():.2f}-{rt8.max():.2f}, delta {d8.min():.2f}-{d8.max():.2f}")
print(f"   Table 8 rt above the largest rt in Tables 2 and 6 ({rt_obs.max():.3f}): {int(np.sum(rt8 > rt_obs.max()))} of 20; "
      f"Table 8 delta above 20: {int(np.sum(d8 > 20))} of 20; Tables 2 and 6 delta above 20: {int(np.sum(d_obs > 20))} of 15")

print("5. Do the printed ANN predictions follow the inputs? (Spearman rank correlation)")
A = np.r_[a1, a2]
print(f"   Table 8, predictions vs delta (n=20): {spearman(d8, A):+.2f}; vs rt: {spearman(rt8, A):+.2f}")
f6 = np.array([float(r["FFBP"]) for r in t6])
print(f"   Table 6, FFBP vs delta (n=10): {spearman(np.array([float(r['delta']) for r in t6]), f6):+.2f}; "
      f"vs rt: {spearman(np.array([float(r['rt']) for r in t6]), f6):+.2f}")
print("   (no trained network is available here, so this cannot show how the predictions were made)")

print("6. ANN prediction rows in Table 8: range and the FLS input range the paper gives ([0; 10])")
print(f"   ANN prediction 1: {a1.min()}-{a1.max()}; ANN prediction 2: {a2.min()}-{a2.max()}")

print("7. Saved rngdetect screens of this paper's other tables (screen/*.json)")
for name, label in (("screen_table8.json", "Table 8, all six rows"),
                    ("screen_table6.json", "Table 6, all ten columns"),
                    ("screen_table2.json", "Table 2, all nine columns")):
    d = json.load(open(HERE / "screen" / name))
    hits = [(h["family"], h["generator"], h["seed"], h["offset"], h["n"]) for h in d["hits"]]
    print(f"   {label}: {d['n_sequences']} sequences screened, {len(hits)} hit(s) {hits}")

print("8. Panel (b): the printed AVG values against the means of the printed ANN predictions per mode")
printed_avg = {"AVG11": 8.47, "AVG12": 8.03, "AVG13": 7.67, "AVG21": 7.98, "AVG22": 6.70, "AVG23": 6.84}
groups = {"AVG11": a1[0:2], "AVG12": a1[2:5], "AVG13": a1[5:10], "AVG21": a2[0:2], "AVG22": a2[2:5], "AVG23": a2[5:10]}
n_near = n_floor = n_round = 0
for k, v in groups.items():
    m = float(np.mean(v))
    fl, rd = np.floor(m * 100 + 1e-9) / 100, np.round(m + 1e-9, 2)
    n_near += abs(printed_avg[k] - m) < 0.01
    n_floor += printed_avg[k] == fl
    n_round += printed_avg[k] == rd
    print(f"   {k}: mean {m:.4f}, printed {printed_avg[k]:.2f}")
print(f"   within 0.01 of the mean: {n_near} of 6; equal to the mean cut off at 2 decimals: {n_floor} of 6; "
      f"equal to the mean rounded to 2 decimals: {n_round} of 6")
print("   (panel (b)'s eval1 = 9.00, eval2 = 7.00 come from the FLS, whose 27 rules are not printed, so they are not recomputed here)")
