# Reproducing data in "Spin-selected electron transfer in liquid–solid contact electrification" with a random number generator

**Summary**

- 1,753 replicate cells in 117 rows of the paper's Source Data workbook (sheets Figure 1c to 1f, 2a to 2e, 3a and 3b) are reproduced exactly, at the printed 2 decimals, by `round(a + b*z, 2)`, where `z` is MATLAB's `randn` stream after `rng('default')` and `a`, `b` are a round shift and scale chosen per row.
- 104 rows read 15 consecutive draws, one per replicate cell; 12 rows read 15 draws with a few draws in between left unused; 1 row reproduces 13 of its 15 cells. The other 84 rows of the workbook's replicate tables, including all of Figures 3c, 3d and S3, S5, S7, are not reproduced.
- The paper presents these values as measured and calculated charge densities ("Source data are provided as a Source Data file"). It does not say that any of them were simulated or randomly generated.
- Supporting observation: from stream position 450 on, every 15-draw row starts at a multiple of 15, in the order of the sheets (Figures 1d to 2e); some rows in different sheets read the same draws with different `a` and `b`.

## Paper

Shiquan Lin, Laipan Zhu, Zhen Tang, Zhong Lin Wang, "Spin-selected electron transfer in liquid–solid contact electrification", *Nature Communications* 13, 5230 (2022). DOI [10.1038/s41467-022-32984-9](https://doi.org/10.1038/s41467-022-32984-9); [Europe PMC PMC9445095](https://europepmc.org/article/PMC/PMC9445095).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The Source Data workbook (`41467_2022_32984_MOESM2_ESM.xlsx`, one sheet per figure panel) holds, in each row, 15 replicate values (cells B to P) of a charge density in μC/m² for one field strength, O₂ concentration, liquid, temperature or step, followed by an "Average (uC/m2)" and an "SD (uC/m2)" column. `make_csv.py` transcribes the 201 rows with at least 10 replicate cells into `PMC9445095-magnetic-field-charge-transfer.csv` (3,015 cells).

What the paper says about them:

- Results: "the magnetic field-induced transferred charge densities on the sample surfaces were calculated, as shown in Fig. 1c" (Effect of the magnetic field on the liquid–solid CE).
- Results: "Figure 2a, b illustrate the triboelectric charge densities on the Fe3O4 and CoFe2O4 surfaces after contact with DI water (with different O2 concentrations)."
- Figure 1 caption: "The shaded areas around the data point indicate error bars. (Error bar are defined as s. d.) Source data are provided as a Source Data file."
- Data availability: "All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Information. Source data are provided as a Source Data file. The source data underlying all figures can be found in the Source Data file."
- I found no statement of the number of replicates in the Methods or captions, and no passage about simulated, random or synthetic values.

## Finding

```matlab
% Generates the replicate cells (cells B to P) of the Source Data workbook of Lin, Zhu, Tang & Wang,
% Nature Communications 13, 5230 (2022), from MATLAB's default random stream.
% Each row below is one spreadsheet row: round(a + b*z(p + 1), 2) for the 0-based stream positions p.
rng('default')                       % Mersenne Twister, seed 5489 (same as rng(0))
z = randn(2850, 1);                  % draws 0 to 2849; the last row ends at draw 2849

% sheet, Excel row, a, b, 0-based stream positions of cells B to P in order
rows = {
  'Figure 1c', 5, 9.0, 2.04, [61:65 67:74 78:79];
  'Figure 1c', 7, 44.03, 2.04, [26:38];
  'Figure 1c', 12, 5.2, 0.64, [100 102 104 106:107 109:112 114:119];
  'Figure 1c', 13, 6.0, 0.74, [121:123 125:133 135 137:138];
  'Figure 1c', 14, 10.0, 0.84, [140 142:144 146 148:155 157:158];
  'Figure 1c', 15, 30.0, 2.02, [160:168 173:178];
  'Figure 1c', 16, 56.5, 3.24, [180 182:188 190:192 195:196 198:199];
  'Figure 1c', 20, 3.9, 0.64, [200:207 210:215 218];
  'Figure 1c', 21, 4.0, 1.04, [221:223 225:230 234:239];
  'Figure 1c', 23, 5.8, 1.24, [260 262 264:266 269:277 279];
  'Figure 1d', 4, -1.06, 0.5, [301:305 308:317];
  'Figure 1d', 5, 8.0, 1.24, [320 322:326 329:334 336:337 339];
  'Figure 1d', 6, 18.7, 1.68, [340:341 343:348 351:355 357 359];
  'Figure 1d', 8, 71.8, 2.64, [385:399];
  'Figure 1d', 12, 4.086, 0.86, [420:434];
  'Figure 1d', 13, 6.0, 1.04, [435:449];
  'Figure 1d', 14, 10.19, 1.36, [450:464];
  'Figure 1d', 15, 21.58, 2.04, [495:509];
  'Figure 1d', 16, 44.63, 3.24, [510:524];
  'Figure 1d', 20, 2.87, 1.24, [525:539];
  'Figure 1d', 21, 3.0, 0.64, [540:554];
  'Figure 1d', 22, 5.08, 1.08, [555:569];
  'Figure 1d', 23, 4.35, 1.24, [570:584];
  'Figure 1d', 24, 4.63, 0.98, [585:599];
  'Figure 1e', 4, 3.78, 0.64, [600:614];
  'Figure 1e', 5, 9.0, 1.72, [615:629];
  'Figure 1e', 6, 21.244, 2.44, [690:704];
  'Figure 1e', 7, 45.603, 2.62, [720:734];
  'Figure 1e', 8, 64.72, 2.5, [735:749];
  'Figure 1e', 12, 5.32, 0.7, [750:764];
  'Figure 1e', 13, 6.0, 0.42, [765:779];
  'Figure 1e', 14, 17.19, 1.68, [795:809];
% first 40 of 132 lines; the full program is generate.m
```

- **Rows and cells.** 117 of the 201 transcribed rows have cells reproduced: 1,753 of 3,015 cells. `replay.py` lists, for each row, `a`, `b` and the stream positions (`BLOCKS`).
- **Scale and shift.** `a` ranges from −1.06 to 398.8 (at most 3 decimals) and `b` from 0.1 to 17.2 (at most 2 decimals). Across the 116 rows with 15 draws, `a` is close to the row's own Average (median |Average − a|/b = 0.15) and `b` close to its SD (median SD/b = 0.99).
- **Stream positions.** The rows use draws 15 to 2849 (1,642 distinct positions). The values `z` at these positions have mean 0.03 and SD 0.99.
- **Unused draws.** In 12 rows (Figure 1c rows 5, 12–16, 20, 21, 23; Figure 1d rows 4–6), all in the first 360 draws, the 15 cells match draws spread over 17 to 20 positions, with 2 to 5 positions unused in between. These alignments were found by search (`checks.py` item 5).
- **Not stated in the paper.** The paper does not say the values were simulated or generated.

`python replay.py` regenerates every claimed cell and exits non-zero on any mismatch. Its last line:

```
1753 of 1753 claimed cells reproduced exactly at the printed 2 decimals
```

`octave --no-gui --quiet replay.m` prints the same line (it rebuilds MATLAB's `randn` from the stored Mersenne Twister state; in MATLAB it calls `randn` itself).

### Technical notes

- MATLAB's `randn` is a 256-layer ziggurat on the Mersenne Twister's 32-bit words (two words per attempt, wedge and tail tests). `replay.py` rebuilds it from NumPy's `RandomState(5489)` words; the first draws equal MATLAB's documented 0.5377, 1.8339, −2.2588, 0.8622. `rng('default')` is the same as `rng(0)`.
- Stream positions are 0-based in `replay.py` and `compare.csv`; `replay.m` adds 1.
- The automatic kit in `rngdetect_replay_kit/` cannot replay MATLAB's `randn` (its tables show "—"); `replay.py` and `replay.m` here do, for the 734 cells it lists and 1,019 more.
- A cell is claimed only when `f"{a + b*z:.2f}"` equals the printed value. `compare.csv` holds the exact generated value and published − generated.

## Published vs generated values

Cells B, C, D, E and P of eight rows (generated value rounded as printed). `compare.csv` holds all 1,753 cells; the table is built by `readme_tables.py`.

<table>
<tr><th rowspan="2">sheet, row</th><th rowspan="2">what</th><th colspan="2">cell B</th><th colspan="2">cell C</th><th colspan="2">cell D</th><th colspan="2">cell E</th><th colspan="2">cell P</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Figure 1d, row 8</td><td>Fe3O4, 0.5 T</td><td>76.76</td><td>76.76</td><td>74.28</td><td>74.28</td><td>73.88</td><td>73.88</td><td>69.49</td><td>69.49</td><td>73.65</td><td>73.65</td></tr>
<tr><td>Figure 1e, row 8</td><td>Fe3O4, 0.5 T</td><td>61.15</td><td>61.15</td><td>62.18</td><td>62.18</td><td>64.19</td><td>64.19</td><td>63.91</td><td>63.91</td><td>60.64</td><td>60.64</td></tr>
<tr><td>Figure 2a, row 14</td><td>field off, O2 0 mg/L</td><td>165.35</td><td>165.35</td><td>200.04</td><td>200.04</td><td>190.26</td><td>190.26</td><td>204.90</td><td>204.90</td><td>177.06</td><td>177.06</td></tr>
<tr><td>Figure 2b, row 19</td><td>field on, O2 2.5 mg/L</td><td>376.52</td><td>376.52</td><td>406.04</td><td>406.04</td><td>411.82</td><td>411.82</td><td>424.68</td><td>424.68</td><td>398.74</td><td>398.74</td></tr>
<tr><td>Figure 2e, row 3</td><td>Fe3O4, 293 K</td><td>70.96</td><td>70.96</td><td>63.51</td><td>63.51</td><td>60.76</td><td>60.76</td><td>73.04</td><td>73.04</td><td>69.89</td><td>69.89</td></tr>
<tr><td>Figure 3a, row 7</td><td>field on</td><td>348.85</td><td>348.85</td><td>313.86</td><td>313.86</td><td>323.17</td><td>323.17</td><td>282.22</td><td>282.22</td><td>304.74</td><td>304.74</td></tr>
<tr><td>Figure 3b, row 4</td><td>Immerse in DI water</td><td>328.90</td><td>328.90</td><td>363.44</td><td>363.44</td><td>323.54</td><td>323.54</td><td>329.65</td><td>329.65</td><td>313.70</td><td>313.70</td></tr>
<tr><td>Figure 1c, row 21</td><td>SiO2, 0.2 T (draws skipped)</td><td>5.67</td><td>5.67</td><td>5.28</td><td>5.28</td><td>3.76</td><td>3.76</td><td>3.54</td><td>3.54</td><td>5.29</td><td>5.29</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Coverage.** 116 rows are complete (15 of 15 cells) and Figure 1c row 7 has 13 of 15. Per sheet, reproduced rows / transcribed rows: 1c 10/15, 1d 14/15, 1e 15/15, 1f 14/15, 2a 11/12, 2b 12/12, 2c 19/20, 2d 2/4, 2e 11/12, 3a 4/6, 3b 5/6, and 0 of 21, 21, 15, 4 and 8 rows in 3c, 3d, S3, S5, S7.
2. **Average and SD columns.** They are computed from the printed 2-decimal cells (never from the unrounded draws). Figures 1e to 3a (96 rows) leave the first replicate cell (B) out: Average and sample SD cover cells C to P. Figures 1d, 3b, 3c, 3d, S3, S5, S7 and 10 rows of 1c use all 15 cells with the sample SD; the 5 Fe3O4 rows of 1c use the population SD.
3. **Shared draws.** 111 stream positions are read by two rows (12 row pairs) with different `a`, `b`: for example Figure 1d row 12 (CoFe2O4, 0.1 T) and Figure 3b row 7 ("magnetic field on") both read draws 420–434. Figure 2d's DMF and Hexane rows are identical to the 0.5 T rows of Figure 2c; its DMSO and THF rows differ from them in all 15 cells.
4. **Grid.** All 92 rows with 15 draws starting at position 450 or later start at a multiple of 15. The 25 rows before 450 (Figures 3a, 3b, 1c, 1d) start at 15, 26, 61, 100, 120, … and overlap each other. Past 450, 37 stretches of 15 to 120 draws are read by no row (listed in the output).
5. **Unused draws.** The 50 unused draws in the 12 rows have mean −0.50; 33 are negative. Null test: with the same `a`, `b` and the same allowance of unused draws, 276 other stream windows gave 0 full alignments.
6. **Text against workbook.** "up to 65 μC m −2 and 55 μC m −2" (Results) against Averages of 66.44 (Figure 1c row 8, not reproduced) and 56.91 (row 16, reproduced).
7. **Screen cells.** All 734 cells the original screen claimed are among the 1,753 (the screen flagged 9 findings; the other 1,019 cells are new).

## Not explained

- **84 rows not reproduced:** all rows of Figure 3c (21), 3d (21), S3 (15), S5 (4) and S7 (8); and Figure 1c rows 4, 6, 8, 22, 24; 1d row 7; 1f row 12; 2a row 17; 2c row 8; 2d DMSO and THF; 2e row 4; 3a rows 5, 6; 3b row 9. Also cells O and P of Figure 1c row 7. They may be drawn differently (another generator or procedure), edited after drawing, or measured; I have no evidence which.
- **Search evidence.** `screen/window_search.txt`: over the first 30,000 draws, no 8-cell window fits any of these rows except Figure 1c row 7; a pair test gives 3 to 6 matching cells of 15, the chance level. `screen/rngdetect_screen_unmatched_rows.json` is an `rngdetect` CPU screen of the 89 rows then unreproduced (all indexed generators, no `--deep`): two partial hits only, Figure 1c row 16 (reproduced here with unused draws) and Figure 1d row 7, cells F to L at draws 369–375 (a ≈ 52.688, b ≈ 2.901; fits within rounding but with non-round `a`, `b`, and the other 8 cells do not align), which is not claimed.
- Why 12 rows leave draws unused, and why 37 stretches of the stream are read by no row, is unknown.
- The sheets of instrument exports (Figure 2f, S2, S8 to S11) were not tabulated; the original screen tested 977 sequences of this workbook and flagged only the nine findings above.

## Open checks

- The authors' scripts, if any, are not available; whether a script produced the Source Data is unknown.
- No earlier version (preprint or thesis) was searched for: web search was unavailable in this run.
- The figures in the PDF were not digitised, so I did not check whether they are plotted from these rows.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-14).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1c], row '0.4' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 26–37 | — of 12 |
| F2B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1d], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 385–395 | — of 11 |
| F2B2 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1d], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 513–523 | — of 11 |
| F3B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1e], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 735–749 | — of 15 |
| F3B2 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1e], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 840–854 | — of 15 |
| F3B3 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1e], row '0.4' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 720–730 | — of 10 |
| F4B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1f], row '0.4' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1140–1154 | — of 15 |
| F4B2 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1f], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1155–1169 | — of 15 |
| F4B3 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 1f], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1275–1289 | — of 15 |
| F5B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1425–1439 | — of 15 |
| F5B2 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1560–1574 | — of 15 |
| F5B3 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1575–1589 | — of 15 |
| F5B4 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1665–1679 | — of 15 |
| F5B5 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '2.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1680–1694 | — of 15 |
| F5B6 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1695–1709 | — of 15 |
| F5B7 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1710–1724 | — of 15 |
| F5B8 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1725–1739 | — of 15 |
| F5B9 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '1.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1770–1784 | — of 15 |
| F5B10 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1800–1814 | — of 15 |
| F5B11 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2a], row '2.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1845–1859 | — of 15 |
| F6B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1890–1904 | — of 15 |
| F6B2 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1905–1919 | — of 15 |
| F6B3 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1920–1934 | — of 15 |
| F6B4 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '1.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1935–1949 | — of 15 |
| F6B5 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1965–1979 | — of 15 |
| F6B6 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '2.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2025–2039 | — of 15 |
| F6B7 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '0' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2055–2069 | — of 15 |
| F6B8 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '0.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2085–2099 | — of 15 |
| F6B9 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '1' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2115–2129 | — of 15 |
| F6B10 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '1.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2130–2144 | — of 15 |
| F6B11 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '2' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2145–2159 | — of 15 |
| F6B12 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2b], row '2.5' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2160–2174 | — of 15 |
| F7B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '293' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2550–2564 | — of 15 |
| F7B2 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '309' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2610–2624 | — of 15 |
| F7B3 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '317' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2640–2654 | — of 15 |
| F7B4 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '325' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2670–2684 | — of 15 |
| F7B5 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '293' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2730–2744 | — of 15 |
| F7B6 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '301' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2760–2774 | — of 15 |
| F7B7 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '309' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2775–2789 | — of 15 |
| F7B8 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '317' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2790–2804 | — of 15 |
| F7B9 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 2e], row '325' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 2820–2834 | — of 15 |
| F8B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3a], row 'Immerse in DI water' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 15–29 | — of 15 |
| F8B2 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3a], row 'magnetic field on' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 120–134 | — of 15 |
| F8B3 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3a], row 'magnetic field off' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 135–149 | — of 15 |
| F8B4 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3a], row 'magnetic field on' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 165–179 | — of 15 |
| F9B1 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3b], row 'Immerse in DI water' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 210–224 | — of 15 |
| F9B2 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3b], row 'magnetic field on' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 375–389 | — of 15 |
| F9B3 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3b], row 'magnetic field off' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 405–419 | — of 15 |
| F9B4 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3b], row 'magnetic field on' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 420–434 | — of 15 |
| F9B5 | 41467_2022_32984_MOESM2_ESM.xlsx [Figure 3b], row 'magnetic field off' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 435–449 | — of 15 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC9445095-magnetic-field-charge-transfer.csv` | the 201 replicate rows of the Source Data workbook, transcribed (`make_csv.py`) |
| `replay.py` | regenerates the 1,753 cells with NumPy only; writes `compare.csv` and `not_reproduced.csv` |
| `replay.m`, `zig_randn_from_state.m`, `mt19937_seed5489_state.txt` | the same in MATLAB / GNU Octave |
| `compare.csv` | published, generated and diff for every claimed cell |
| `not_reproduced.csv` | rows with cells not reproduced |
| `checks.py` | the supporting observations above |
| `window_search.py`, `screen/` | search for stream windows in the unreproduced rows; `rngdetect` screen output |
| `readme_tables.py`, `make_csv.py` | builds the table above from `compare.csv`; transcribes the workbook (needs `openpyxl` and `sources/`) |
| `sources/` | the workbook copy used (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
# optional, about 2 minutes: python window_search.py > screen/window_search.txt
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "Research was supported by the National Key R & D Project from Minister of Science and Technology (2021YFA1201601), National Natural Science Foundation of China (Grant No. 52005044)."
