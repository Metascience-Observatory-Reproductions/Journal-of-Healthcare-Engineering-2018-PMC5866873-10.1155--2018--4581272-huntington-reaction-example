# Reproducing data in "ANN and Fuzzy Logic Based Model to Evaluate Huntington Disease Symptoms" with a random number generator

**Summary**

- 33 cells of Table 8, panel (a), are reproduced exactly: all of `rt1` and `delta1`, `rt2` for attempts 1–5, and `delta2` for 8 of 10 attempts. The recipe is a uniform draw from MATLAB's default random stream (Mersenne Twister, seed 5489), 40 consecutive draws starting at position 3,880, each value cut off (floor) to two decimals.
- The paper calls Table 8 an "example of hybrid model results for evaluation of a single test subject" and a "simulation example", but also says "data samples were collected at different time moments". It does not say the feature values were randomly generated.
- Five `rt2` cells (attempts 6–10) are not the next draws; they equal `rt1` attempts 6–10. Two `delta2` cells (attempts 5 and 7) are near misses, not reproduced.
- The ANN predictions in Table 8 are not reproduced by any generator; the panel (b) averages follow from them.

## Paper

Lauraitis A., Maskeliūnas R., Damaševičius R. "ANN and Fuzzy Logic Based Model to Evaluate Huntington Disease Symptoms." *Journal of Healthcare Engineering* 2018, volume 2018, Article ID 4581272. [doi:10.1155/2018/4581272](https://doi.org/10.1155/2018/4581272) · [Europe PMC](https://europepmc.org/article/PMC/PMC5866873).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

Table 8, "Example of hybrid model results for evaluation of a single test subject." Panel (a) has, for three modes (2, 3 and 5 on-screen objects, 2 + 3 + 5 = 10 attempts), the two features of the reaction test, `rt1` and `delta1` ("data portion 1"), the ANN's prediction for each attempt, then `rt2`, `delta2` and the ANN prediction again ("data portion 2"). Panel (b) averages the predictions per mode and gives the fuzzy system's result. `table8.csv` has panel (a) transcribed.

What the paper says:

- Section 2.4: "The subject's reaction time (rt) and the Euclidian distance between the two points of true and touched positions (delta) serve as features which are incorporated as input variables to ANN."
- Section 2.3: "The collected dataset consists of 3032 data examples collected from 20 test subjects (10—healthy and 10—HD patients)." The Table 2 caption reads "Collected data from mobile application (random sample data of 5 records)"; the Table 6 table gives a "data sample of 10 records from 1 test subject".
- Section 4: "Table 8 illustrates impaired reaction condition simulation example on a single test subject using the FLS system. In order to make comparison, data samples were collected at different time moments. Feature (rt1, delta1, rt2, and delta2) values are presented in all three modes (10 attempts), thus giving two separate ANN (in the example provided, FFBP model was used) prediction outputs, which are used to calculate average values and evaluate the reaction condition in the FLS."
- There is no data availability statement. No sentence says the Table 8 feature values were simulated, generated or randomly drawn.

## Finding

Run in a fresh MATLAB session:

```matlab
rng('default')                 % MATLAB's startup state: Mersenne Twister, seed 5489
rand(3880,1);                  % 3,880 earlier draws, discarded
rt1    = 10*rand(10,1);        % "rt1",    uniform on [0, 10)
delta1 = 20*rand(10,1);        % "delta1", uniform on [0, 20)
rt2    = 10*rand(10,1);        % "rt2"
delta2 = 20*rand(10,1);        % "delta2"
% printed with 2 decimals, cut off (floor), not rounded
```

- The four blocks are consecutive: draws 3,881–3,920 of the stream, in the order `rt1`, `delta1`, `rt2`, `delta2`, so one program drew them one after the other. What used the first 3,880 draws is unknown.
- Both features are uniform: `rt` between 0 and 10, `delta` between 0 and 20. Printed values are the generated values cut off after the second decimal: all 33 cells match under floor, only 22 of 33 under rounding to nearest (`checks.py`, item 1).
- Derived values: none in panel (a). Panel (b)'s averages follow from the printed ANN predictions, not from the draws (see below).
- The paper does not say these values were simulated or randomly generated.

How to run: `python replay.py` writes `compare.csv` and ends with

```
33 of 33 claimed cells (rt1, delta1, rt2 attempts 1-5, delta2 minus attempts 5 and 7) reproduced exactly at 2 decimals.
```

`octave --no-gui --quiet replay.m` ends with `33 of 33 claimed cells reproduced exactly at 2 decimals in MATLAB/Octave.`

## Published vs generated values

Table 8 (a) with the paper's own row names. "Published" is the printed value; "generated" is the script's draw cut off at two decimals; `compare.csv` has the unrounded draws and differences. Italic generated values are not claimed as reproduced (see *Not explained*). The paper's "ANN prediction 1" and "ANN prediction 2" rows are left out because no generator reproduces them.

<table>
  <thead>
    <tr>
      <th rowspan="2">attempt</th><th rowspan="2">Mode</th>
      <th colspan="2">rt1</th>
      <th colspan="2">delta1</th>
      <th colspan="2">rt2</th>
      <th colspan="2">delta2</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td>Mode 1 (2 objects)</td><td align="right">4.75</td><td align="right">4.75</td><td align="right">3.32</td><td align="right">3.32</td><td align="right">8.62</td><td align="right">8.62</td><td align="right">1.42</td><td align="right">1.42</td></tr>
    <tr><td align="center">2</td><td>Mode 1 (2 objects)</td><td align="right">8.05</td><td align="right">8.05</td><td align="right">2.99</td><td align="right">2.99</td><td align="right">8.96</td><td align="right">8.96</td><td align="right">9.78</td><td align="right">9.78</td></tr>
    <tr><td align="center">3</td><td>Mode 2 (3 objects)</td><td align="right">5.30</td><td align="right">5.30</td><td align="right">4.05</td><td align="right">4.05</td><td align="right">1.89</td><td align="right">1.89</td><td align="right">16.99</td><td align="right">16.99</td></tr>
    <tr><td align="center">4</td><td>Mode 2 (3 objects)</td><td align="right">2.27</td><td align="right">2.27</td><td align="right">19.09</td><td align="right">19.09</td><td align="right">6.60</td><td align="right">6.60</td><td align="right">19.94</td><td align="right">19.94</td></tr>
    <tr><td align="center">5</td><td>Mode 2 (3 objects)</td><td align="right">7.09</td><td align="right">7.09</td><td align="right">0.31</td><td align="right">0.31</td><td align="right">9.41</td><td align="right">9.41</td><td align="right">0.89</td><td align="right"><i>0.08</i></td></tr>
    <tr><td align="center">6</td><td>Mode 3 (5 objects)</td><td align="right">1.48</td><td align="right">1.48</td><td align="right">19.15</td><td align="right">19.15</td><td align="right">1.48</td><td align="right"><i>9.75</i></td><td align="right">10.85</td><td align="right">10.85</td></tr>
    <tr><td align="center">7</td><td>Mode 3 (5 objects)</td><td align="right">6.58</td><td align="right">6.58</td><td align="right">0.51</td><td align="right">0.51</td><td align="right">6.58</td><td align="right"><i>1.07</i></td><td align="right">17.27</td><td align="right"><i>17.22</i></td></tr>
    <tr><td align="center">8</td><td>Mode 3 (5 objects)</td><td align="right">6.33</td><td align="right">6.33</td><td align="right">19.42</td><td align="right">19.42</td><td align="right">6.33</td><td align="right"><i>1.78</i></td><td align="right">18.18</td><td align="right">18.18</td></tr>
    <tr><td align="center">9</td><td>Mode 3 (5 objects)</td><td align="right">2.29</td><td align="right">2.29</td><td align="right">5.95</td><td align="right">5.95</td><td align="right">2.29</td><td align="right"><i>7.46</i></td><td align="right">16.90</td><td align="right">16.90</td></tr>
    <tr><td align="center">10</td><td>Mode 3 (5 objects)</td><td align="right">1.82</td><td align="right">1.82</td><td align="right">10.50</td><td align="right">10.50</td><td align="right">1.82</td><td align="right"><i>0.49</i></td><td align="right">17.57</td><td align="right">17.57</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Cut off, not rounded.** All 33 claimed cells equal the draw cut off at two decimals; rounding to nearest matches 22 of 33.
2. **Repeated values.** The printed `rt2` for attempts 6–10 (1.48, 6.58, 6.33, 2.29, 1.82) equals `rt1` for attempts 6–10 in 5 of 5 cells. The draws at those stream positions (3,905–3,909) would print as 9.75, 1.07, 1.78, 7.46, 0.49. The `delta2` values for the same attempts are not repeats of `delta1`.
3. **Near misses.** `delta2` attempt 5 prints 0.89 where the draw is 0.0879 (floor 0.08); attempt 7 prints 17.27 where the draw is 17.2270 (floor 17.22). The other 8 `delta2` cells match.
4. **Ranges against the collected-data tables.** Tables 2 and 6 (15 records) have `rt` 0.240–3.886 and `delta` 1.414–267.0, with 14 of 15 `delta` above 20. Table 8 (20 values each) has `rt` 1.48–9.41 (12 of 20 above 3.886) and `delta` 0.31–19.94 (none above 20). Different subjects or units could explain this; the paper does not discuss it.
5. **ANN predictions vs inputs.** In Table 8 the predictions fall as `delta` rises (Spearman −0.87, n = 20), as FFBP does in Table 6 (−1.00, n = 10). This does not show how the predictions were made: the trained network is not available.
6. **Panel (b) averages.** The six printed `AVG` values are each within 0.01 of the mean of the printed ANN predictions for that mode. 5 of 6 equal the mean cut off at two decimals; the sixth is 7.975 printed as 7.98.
7. **Other tables.** Saved `rngdetect` screens (`screen/`) of Table 8 as one six-column CSV found only `rt1` and `delta1`; the 5 `rt2` and 8 `delta2` cells were found by reading the stream at the next positions (`replay.py`), because the screen needs longer runs. Table 6 (20 sequences) and Table 2 (5 sequences) produced no hits.

## Not explained

- **`rt2`, attempts 6–10.** They equal `rt1` attempts 6–10. Possible explanations: a copy-and-paste during table preparation, or the same inputs reused for mode 3. Not established.
- **`delta2`, attempts 5 and 7** (0.89 and 17.27). Each is close to a draw (0.0879, 17.2270) but does not equal it at the printed precision. A typing error is one possibility; not established.
- **"ANN prediction 1" and "ANN prediction 2"** (20 values): no generator in the screen's index reproduces them. They may be outputs of the trained FFBP network, which we cannot run.
- **Panel (b)** `eval1` = 9.00, `eval2` = 7.00, the conditions and the "Impaired reaction condition" conclusion come from the fuzzy system, whose 27 rules are not all printed. Not recomputed.
- **What used draws 1–3,880** of the stream, and why `rt` runs to 10 and `delta` to 20 while the paper's own `rt` and `delta` data (Tables 2 and 6) do not.
- Tables 2 and 6 have no value reproduced by any generator (`screen/`, check 7). Tables 1, 3, 4 and 5 are text or labels. Table 7's means and 95% intervals come from 20 training repeats that are not given, so they cannot be recomputed.

## Open checks

- Whether the authors describe Table 8 as invented inputs for illustration. The wording "simulation example" suggests this, while "data samples were collected at different time moments" suggests recorded values. A reader with the dataset could check whether any of these 20 (`rt`, `delta`) pairs appear in it.
- Earlier versions (a thesis, preprint or conference paper by the authors) were not searched for.
- Whether the printed ANN predictions follow from the paper's FFBP model applied to these inputs.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper
presents as data or results exactly from a standard random-number generator with a
well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
authors probably used that language), so you do not need to trust any detection tool: run
them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and
this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
cell it reports as reproduced equals the published value, and any published cell that does
not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's
output. It does not show how they got there. There can be innocent explanations, such as a
placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
anonymisation. The sections above state what the paper says about the values and what is
still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | (a), row 'rt1' | `np.random.seed(5489)`, then `0 + 10 * np.random.random_sample(3890)` | `rng('default')`, then `0 + 10 * rand(3890, 1)` | 3880–3889 | 10 of 10 |
| F1B2 | (a), row 'delta1' | `np.random.seed(5489)`, then `0 + 20 * np.random.random_sample(3900)` | `rng('default')`, then `0 + 20 * rand(3900, 1)` | 3890–3899 | 10 of 10 |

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
| `table8.csv` | Table 8 panel (a) transcribed, with the paper's row names |
| `replay.py` | regenerates the values with NumPy only and compares every cell; writes `compare.csv` |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave, and the Mersenne Twister state Octave loads |
| `checks.py` | the consistency checks above |
| `compare.csv` | published, generated (unrounded) and difference for each cell |
| `screen/` | saved `rngdetect screen` output and the CSVs screened (Tables 2, 6, 8) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated.** None in the article.
