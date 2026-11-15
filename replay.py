"""Regenerate the replicate values of the Source Data workbook (Supplementary Data 1) of Lin, Zhu,
Tang & Wang, "Spin-selected electron transfer in liquid-solid contact electrification",
Nature Communications 13, 5230 (2022), https://doi.org/10.1038/s41467-022-32984-9, from MATLAB's
default random stream.

One stream of standard normal draws, z = randn(2850, 1) after rng('default') (the Mersenne Twister
seeded with 5489, MATLAB's ziggurat transform for randn), is read at the positions listed in BLOCKS.
Each listed spreadsheet row holds its replicate cells B, C, D, ... as printed to 2 decimals:
    cell = round(a + b * z[position], 2)
BLOCKS gives sheet, Excel row, a, b and the 0-based stream positions of the cells in order.
A run such as '1425-1439' is 15 consecutive draws; a position list with gaps, such as
'100,102,104,106-107', means that the draws between were not used.

MATLAB's randn has no public specification, so it is re-implemented below on the raw 32-bit
outputs of the Mersenne Twister (NumPy's legacy RandomState with seed 5489 supplies those). The
re-implementation reproduces MATLAB's randn to about 6e-15 (checks.py prints the first draws
against the values MATLAB documents); replay.m uses MATLAB's own randn.

Run:  python replay.py     (needs only numpy; exits non-zero unless every claimed cell reproduces)
Writes compare.csv (every claimed cell) and not_reproduced.csv (every transcribed row that has
cells not reproduced).
"""

import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
DATA = HERE / "PMC9445095-magnetic-field-charge-transfer.csv"
N_DRAWS = 2850          # draws 0 .. 2849 are read; the last block ends at 2849
CELLS = "BCDEFGHIJKLMNOP"

# ---------------------------------------------------------------- MATLAB randn (ziggurat on MT19937)
R_TAIL = 3.6541528853610088        # start of the tail (Marsaglia & Tsang, 256 layers)


def _ziggurat_tables():
    M = 2.0 ** 52
    v = R_TAIL * math.exp(-R_TAIL ** 2 / 2) + math.sqrt(math.pi / 2) * math.erfc(R_TAIL / math.sqrt(2))
    w, k, f = [0.0] * 256, [0.0] * 256, [0.0] * 256
    x1 = R_TAIL
    w[255], f[255] = x1 / M, math.exp(-0.5 * x1 * x1)
    k[0], w[0], f[0] = int(x1 * f[255] / v * M), v / f[255] / M, 1.0
    for i in range(254, 0, -1):
        x = math.sqrt(-2 * math.log(v / x1 + f[i + 1]))
        k[i + 1], w[i], f[i] = int(x / x1 * M), x / M, math.exp(-0.5 * x * x)
        x1 = x
    k[1] = 0.0
    return w, k, f


def matlab_randn(n, seed=5489):
    """n draws of MATLAB's randn after rng('default') (seed 5489).  Per draw: two 32-bit words a, b;
    layer = (b >> 24) + 1 mod 256; mantissa = ((a >> 3) << 24 | b & 0xFFFFFF) - 2**52 (53 bits,
    signed); accepted when below the layer's bound, else a wedge test with one 53-bit uniform
    (two words) or, in the base layer, the tail algorithm (two uniforms per try)."""
    w, k, f = _ziggurat_tables()
    words = np.random.RandomState(seed).randint(0, 2 ** 32, size=int(n * 2.4) + 400, dtype=np.uint32)
    words = [int(x) for x in words]
    pos = 0

    def nxt():
        nonlocal pos
        pos += 1
        return words[pos - 1]

    def u53():
        a, b = nxt() >> 5, nxt() >> 6
        return (a * 67108864.0 + b) / 9007199254740992.0

    out = np.empty(n)
    for j in range(n):
        while True:
            a, b = nxt(), nxt()
            layer = ((b >> 24) + 1) & 255
            q = (((a >> 3) << 24) | (b & 0xFFFFFF)) - 2 ** 52
            x = q * w[layer]
            if abs(q) < k[layer]:
                break
            if layer == 0:                                   # tail
                while True:
                    xx, yy = -math.log(u53()) / R_TAIL, -math.log(u53())
                    if yy + yy >= xx * xx:
                        break
                x = (R_TAIL + xx) if q > 0 else -(R_TAIL + xx)
                break
            if f[layer] + u53() * (f[layer - 1] - f[layer]) < math.exp(-0.5 * x * x):
                break
        out[j] = x
    return out


# ---------------------------------------------------------------- the rows
# (sheet, Excel row, a, b, stream positions of cells B, C, D, ... (0-based))
BLOCKS = [
    ('Figure 1c', 5, 9.0, 2.04, '61-65,67-74,78-79'),
    ('Figure 1c', 7, 44.03, 2.04, '26-38'),
    ('Figure 1c', 12, 5.2, 0.64, '100,102,104,106-107,109-112,114-119'),
    ('Figure 1c', 13, 6.0, 0.74, '121-123,125-133,135,137-138'),
    ('Figure 1c', 14, 10.0, 0.84, '140,142-144,146,148-155,157-158'),
    ('Figure 1c', 15, 30.0, 2.02, '160-168,173-178'),
    ('Figure 1c', 16, 56.5, 3.24, '180,182-188,190-192,195-196,198-199'),
    ('Figure 1c', 20, 3.9, 0.64, '200-207,210-215,218'),
    ('Figure 1c', 21, 4.0, 1.04, '221-223,225-230,234-239'),
    ('Figure 1c', 23, 5.8, 1.24, '260,262,264-266,269-277,279'),
    ('Figure 1d', 4, -1.06, 0.5, '301-305,308-317'),
    ('Figure 1d', 5, 8.0, 1.24, '320,322-326,329-334,336-337,339'),
    ('Figure 1d', 6, 18.7, 1.68, '340-341,343-348,351-355,357,359'),
    ('Figure 1d', 8, 71.8, 2.64, '385-399'),
    ('Figure 1d', 12, 4.086, 0.86, '420-434'),
    ('Figure 1d', 13, 6.0, 1.04, '435-449'),
    ('Figure 1d', 14, 10.19, 1.36, '450-464'),
    ('Figure 1d', 15, 21.58, 2.04, '495-509'),
    ('Figure 1d', 16, 44.63, 3.24, '510-524'),
    ('Figure 1d', 20, 2.87, 1.24, '525-539'),
    ('Figure 1d', 21, 3.0, 0.64, '540-554'),
    ('Figure 1d', 22, 5.08, 1.08, '555-569'),
    ('Figure 1d', 23, 4.35, 1.24, '570-584'),
    ('Figure 1d', 24, 4.63, 0.98, '585-599'),
    ('Figure 1e', 4, 3.78, 0.64, '600-614'),
    ('Figure 1e', 5, 9.0, 1.72, '615-629'),
    ('Figure 1e', 6, 21.244, 2.44, '690-704'),
    ('Figure 1e', 7, 45.603, 2.62, '720-734'),
    ('Figure 1e', 8, 64.72, 2.5, '735-749'),
    ('Figure 1e', 12, 5.32, 0.7, '750-764'),
    ('Figure 1e', 13, 6.0, 0.42, '765-779'),
    ('Figure 1e', 14, 17.19, 1.68, '795-809'),
    ('Figure 1e', 15, 34.45, 2.1, '825-839'),
    ('Figure 1e', 16, 53.56, 3.12, '840-854'),
    ('Figure 1e', 20, 4.04, 1.04, '885-899'),
    ('Figure 1e', 21, 5.0, 0.92, '915-929'),
    ('Figure 1e', 22, 7.67, 1.04, '930-944'),
    ('Figure 1e', 23, 3.19, 0.64, '945-959'),
    ('Figure 1e', 24, 2.03, 0.96, '990-1004'),
    ('Figure 1f', 4, -0.21, 0.64, '1005-1019'),
    ('Figure 1f', 5, 6.0, 1.24, '1065-1079'),
    ('Figure 1f', 6, 22.5, 2.5, '1110-1124'),
    ('Figure 1f', 7, 46.6, 6.4, '1140-1154'),
    ('Figure 1f', 8, 65.8, 5.04, '1155-1169'),
    ('Figure 1f', 13, 9.0, 0.68, '1185-1199'),
    ('Figure 1f', 14, 12.2, 0.64, '1200-1214'),
    ('Figure 1f', 15, 19.6, 1.66, '1215-1229'),
    ('Figure 1f', 16, 43.8, 4.12, '1275-1289'),
    ('Figure 1f', 20, 3.89, 0.7, '1290-1304'),
    ('Figure 1f', 21, 7.0, 0.92, '1335-1349'),
    ('Figure 1f', 22, 9.01, 1.04, '1350-1364'),
    ('Figure 1f', 23, 6.4, 1.56, '1395-1409'),
    ('Figure 1f', 24, 9.4, 1.12, '1410-1424'),
    ('Figure 2a', 14, 184.8, 10.0, '1425-1439'),
    ('Figure 2a', 15, 194.0, 9.6, '1560-1574'),
    ('Figure 2a', 16, 206.0, 10.8, '1575-1589'),
    ('Figure 2a', 18, 226.8, 10.8, '1665-1679'),
    ('Figure 2a', 19, 241.6, 11.6, '1680-1694'),
    ('Figure 2a', 24, 189.2, 9.2, '1695-1709'),
    ('Figure 2a', 25, 211.6, 10.0, '1710-1724'),
    ('Figure 2a', 26, 237.2, 11.2, '1725-1739'),
    ('Figure 2a', 27, 256.8, 13.2, '1770-1784'),
    ('Figure 2a', 28, 282.4, 12.0, '1800-1814'),
    ('Figure 2a', 29, 306.0, 14.4, '1845-1859'),
    ('Figure 2b', 4, 254.4, 12.0, '1890-1904'),
    ('Figure 2b', 5, 272.8, 12.8, '1905-1919'),
    ('Figure 2b', 6, 286.4, 15.2, '1920-1934'),
    ('Figure 2b', 7, 304.0, 15.6, '1935-1949'),
    ('Figure 2b', 8, 320.0, 17.2, '1965-1979'),
    ('Figure 2b', 9, 340.0, 16.4, '2025-2039'),
    ('Figure 2b', 14, 256.4, 12.4, '2055-2069'),
    ('Figure 2b', 15, 282.4, 14.0, '2085-2099'),
    ('Figure 2b', 16, 309.2, 13.2, '2115-2129'),
    ('Figure 2b', 17, 336.0, 15.6, '2130-2144'),
    ('Figure 2b', 18, 368.0, 17.2, '2145-2159'),
    ('Figure 2b', 19, 394.8, 16.4, '2160-2174'),
    ('Figure 2c', 5, 0.5, 0.25, '2175-2189'),
    ('Figure 2c', 6, 3.0, 0.35, '2190-2204'),
    ('Figure 2c', 7, 4.5, 0.55, '2205-2219'),
    ('Figure 2c', 9, 30.5, 2.65, '2250-2264'),
    ('Figure 2c', 13, 1.5, 0.1, '2265-2279'),
    ('Figure 2c', 14, 3.0, 0.4, '2280-2294'),
    ('Figure 2c', 15, 5.5, 0.6, '2310-2324'),
    ('Figure 2c', 16, 12.5, 1.1, '2340-2354'),
    ('Figure 2c', 17, 24.5, 2.5, '2355-2369'),
    ('Figure 2c', 21, 1.0, 0.3, '2370-2384'),
    ('Figure 2c', 22, 2.0, 0.3, '2385-2399'),
    ('Figure 2c', 23, 4.0, 0.45, '2400-2414'),
    ('Figure 2c', 24, 7.5, 0.65, '2415-2429'),
    ('Figure 2c', 25, 8.0, 0.6, '2445-2459'),
    ('Figure 2c', 29, 1.5, 0.3, '2475-2489'),
    ('Figure 2c', 30, 2.0, 0.25, '2490-2504'),
    ('Figure 2c', 31, 3.0, 0.55, '2505-2519'),
    ('Figure 2c', 32, 4.0, 0.8, '2520-2534'),
    ('Figure 2c', 33, 6.0, 1.2, '2535-2549'),
    ('Figure 2d', 11, 24.5, 2.5, '2355-2369'),
    ('Figure 2d', 12, 8.0, 0.6, '2445-2459'),
    ('Figure 2e', 3, 68.4, 5.84, '2550-2564'),
    ('Figure 2e', 5, 41.2, 3.92, '2610-2624'),
    ('Figure 2e', 6, 29.2, 2.48, '2640-2654'),
    ('Figure 2e', 7, 20.8, 1.36, '2670-2684'),
    ('Figure 2e', 8, 8.4, 0.92, '2685-2699'),
    ('Figure 2e', 13, 57.204, 4.08, '2730-2744'),
    ('Figure 2e', 14, 44.964, 5.4, '2760-2774'),
    ('Figure 2e', 15, 25.55, 4.08, '2775-2789'),
    ('Figure 2e', 16, 21.1, 3.44, '2790-2804'),
    ('Figure 2e', 17, 12.94, 1.4, '2820-2834'),
    ('Figure 2e', 18, 4.5, 0.6, '2835-2849'),
    ('Figure 3a', 4, 240.8, 11.2, '15-29'),
    ('Figure 3a', 7, 300.0, 16.8, '120-134'),
    ('Figure 3a', 8, 276.0, 12.8, '135-149'),
    ('Figure 3a', 9, 304.8, 12.8, '165-179'),
    ('Figure 3b', 4, 337.2, 15.6, '210-224'),
    ('Figure 3b', 5, 398.8, 17.2, '375-389'),
    ('Figure 3b', 6, 377.2, 16.4, '405-419'),
    ('Figure 3b', 7, 396.0, 16.0, '420-434'),
    ('Figure 3b', 8, 380.8, 15.6, '435-449'),
]


def positions(spec):
    out = []
    for part in spec.split(","):
        lo, _, hi = part.partition("-")
        out.extend(range(int(lo), int(hi or lo) + 1))
    return out


def main():
    z = matlab_randn(N_DRAWS)
    with open(DATA, newline="") as f:
        rows = {(r["sheet"], int(r["excel_row"])): r for r in csv.DictReader(f)}
    cmp_rows, n_ok, n_bad = [], 0, 0
    claimed = set()
    for sheet, xr, a, b, spec in BLOCKS:
        r = rows[(sheet, xr)]
        claimed.add((sheet, xr))
        for i, p in enumerate(positions(spec)):
            cell = CELLS[i]
            pub = float(r[cell])
            gen = a + b * z[p]
            ok = f"{gen:.2f}" == f"{pub:.2f}" and abs(round(gen, 2) - pub) < 1e-9
            n_ok += ok
            n_bad += not ok
            d = pub - gen
            cmp_rows.append([sheet, xr, r["section"], r["x_value"], f"{cell}{xr}", p, repr(pub), repr(float(gen)),
                             "0" if d == 0 else f"{d:.2e}"])
    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sheet", "excel_row", "section", "x_value", "cell", "stream_position",
                    "published", "generated", "diff"])
        w.writerows(cmp_rows)
    nr = 0
    with open(HERE / "not_reproduced.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["sheet", "excel_row", "section", "x_value", "cells_in_row", "cells_reproduced"])
        done = {}
        for c in cmp_rows:
            done[(c[0], c[1])] = done.get((c[0], c[1]), 0) + 1
        for (sheet, xr), r in rows.items():
            n_cells = sum(r[c] != "" for c in CELLS)
            if done.get((sheet, xr), 0) < n_cells:
                nr += 1
                w.writerow([sheet, xr, r["section"], r["x_value"], n_cells, done.get((sheet, xr), 0)])
    n_rows = len(rows)
    print(f"{len(claimed)} of {n_rows} replicate rows have cells reproduced; {nr} rows have cells not reproduced"
          " (not_reproduced.csv)")
    print(f"{n_ok} of {n_ok + n_bad} claimed cells reproduced exactly at the printed 2 decimals")
    sys.exit(0 if n_bad == 0 else 1)


if __name__ == "__main__":
    main()
