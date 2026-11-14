"""Regenerate the feature values of Table 8 (panel a) in PMC5866873 from MATLAB's default stream.

Paper: Lauraitis A., Maskeliunas R., Damasevicius R., "ANN and Fuzzy Logic Based Model to Evaluate
Huntington Disease Symptoms", Journal of Healthcare Engineering 2018.
https://doi.org/10.1155/2018/4581272

MATLAB's `rand` at startup (equivalently `rng('default')`) is the Mersenne Twister seeded with 5489,
and each double is built from two 32-bit outputs exactly as NumPy's legacy
`RandomState.random_sample` builds it. `replay.m` is the MATLAB / Octave version.

Run:  python replay.py      (needs only numpy; exits non-zero if a claimed cell fails to reproduce)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sci = lambda d: "0" if d == 0 else f"{d:.2e}"   # published minus generated

# --- the generating recipe ---------------------------------------------------------------
rs = np.random.RandomState(5489)      # MATLAB: rng('default')  (or a fresh session)
rs.random_sample(3880)                # MATLAB: rand(3880,1)  -- 3,880 earlier draws, discarded
rt1 = 10 * rs.random_sample(10)       # MATLAB: rt1    = 10*rand(10,1)
delta1 = 20 * rs.random_sample(10)    # MATLAB: delta1 = 20*rand(10,1)
rt2 = 10 * rs.random_sample(10)       # MATLAB: rt2    = 10*rand(10,1)
delta2 = 20 * rs.random_sample(10)    # MATLAB: delta2 = 20*rand(10,1)
# every value is printed with 2 decimals, cut off (floor), not rounded

GEN = {"rt1": rt1, "delta1": delta1, "rt2": rt2, "delta2": delta2}

# Cells claimed as reproduced. Not claimed (listed under "Not explained" in the README):
#   rt2, attempts 6-10: printed values equal rt1 attempts 6-10, not the draws at those positions
#   delta2, attempts 5 and 7: printed 0.89 and 17.27, generated 0.0879... and 17.2269...
NOT_CLAIMED = {("rt2", a) for a in range(6, 11)} | {("delta2", 5), ("delta2", 7)}

# --- compare with the published table ----------------------------------------------------
rows = list(csv.DictReader(open(HERE / "table8.csv", encoding="utf-8")))
out, n_ok, n_claimed, unclaimed_ok = [], 0, 0, 0
for i, r in enumerate(rows):
    attempt = int(r["attempt"])
    row = {"attempt": r["attempt"], "Mode": r["Mode"]}
    for col, g in GEN.items():
        pub = r[col]
        ok = int(np.floor(g[i] * 100 + 1e-9)) == int(round(float(pub) * 100))
        claimed = (col, attempt) not in NOT_CLAIMED
        n_claimed += claimed
        n_ok += claimed and ok
        unclaimed_ok += (not claimed) and ok
        row[f"{col}_published"] = pub
        row[f"{col}_generated"] = repr(float(g[i]))
        row[f"{col}_diff"] = sci(float(pub) - float(g[i]))
        row[f"{col}_claimed"] = int(claimed)
        row[f"{col}_reproduced"] = int(ok)
    out.append(row)

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    cols = [k for k in out[0] if not k.endswith(("_claimed", "_reproduced"))]
    w = csv.DictWriter(f, cols, extrasaction="ignore")
    w.writeheader()
    w.writerows(out)

print(f"{'#':>2} | {'rt1':>11} | {'delta1':>13} | {'rt2':>11} | {'delta2':>13}   (published / generated, floor to 2 dp)")
for r in out:
    cells = []
    for c in GEN:
        g = np.floor(float(r[f"{c}_generated"]) * 100 + 1e-9) / 100
        flag = "" if r[f"{c}_reproduced"] == 1 else "*"
        cells.append(f"{r[c + '_published']:>5} {g:>5.2f}{flag:<1}")
    print(f"{r['attempt']:>2} | " + " | ".join(cells))
print("(* = generated value differs from the published one; see README 'Not explained')")
print(f"\n{unclaimed_ok} of {len(rows) * 4 - n_claimed} unclaimed cells happen to equal the generated value.")
print(f"{n_ok} of {n_claimed} claimed cells (rt1, delta1, rt2 attempts 1-5, delta2 minus attempts 5 and 7) "
      f"reproduced exactly at 2 decimals.")
sys.exit(0 if n_ok == n_claimed else 1)
