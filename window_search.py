"""Search the transcribed rows that replay.py does NOT reproduce for windows of the same MATLAB stream.

For each such row (sheet, Excel row) and for the first 30,000 draws of randn after rng('default'):
  1. 8-cell test: for every run of 8 consecutive cells and every stream window of 8 draws, fit
     value = a + b*z by least squares and keep the window when every cell is within 0.0065
     (a printed 2-decimal cell is rounded by 0.005; the extra margin allows for the fit).
  2. pair test: for every window of 15 draws, every pair of cells defines (a, b); count the cells
     within 0.0055 of that line and keep the best count.  A row built from 15 draws gives 15; a
     row with a short run of draws gives that run (6 to 7 cells); unrelated draws give 4 to 5.

Output goes to stdout; run:  python window_search.py > screen/window_search.txt
"""
import csv
import itertools
import sys
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as swv

import replay

NO = 30000
HERE = Path(__file__).resolve().parent


def main():
    z = replay.matlab_randn(NO + 40)
    claimed = {}
    for sheet, xr, a, b, spec in replay.BLOCKS:
        claimed[(sheet, xr)] = len(replay.positions(spec))
    rows = []
    with open(replay.DATA, newline="") as f:
        for r in csv.DictReader(f):
            n = sum(r[c] != "" for c in replay.CELLS)
            key = (r["sheet"], int(r["excel_row"]))
            if claimed.get(key, 0) < n:
                rows.append((key, r, [float(r[c]) for c in replay.CELLS if r[c] != ""]))
    print(f"{len(rows)} rows with cells not reproduced by replay.py; searching draws 0..{NO + 14}")
    W8 = swv(z[:NO + 14], 8)
    W8m = W8.mean(1)
    W8c = W8 - W8m[:, None]
    W8ss = (W8c ** 2).sum(1)
    W15 = swv(z[:NO + 14], 15)[:NO]
    n8 = n_pair6 = 0
    for (sheet, xr), r, v in rows:
        v = np.array(v)
        hits = set()
        for s in range(0, len(v) - 7):
            sub = v[s:s + 8]
            vc = sub - sub.mean()
            b = (W8c @ vc) / W8ss
            a = sub.mean() - b * W8m
            res = np.abs(a[:, None] + b[:, None] * W8 - sub).max(1)
            for o in np.where(res < 0.0065)[0]:
                hits.add(int(o) - s)
        cnt = np.zeros(NO, int)
        for i, j in itertools.combinations(range(len(v)), 2):
            dz = W15[:, i] - W15[:, j]
            ok = np.abs(dz) > 0.3
            b = np.where(ok, (v[i] - v[j]) / np.where(ok, dz, 1.0), 0.0)
            a = v[i] - b * W15[:, i]
            inl = (np.abs(a[:, None] + b[:, None] * W15[:, :len(v)] - v) <= 0.0055).sum(1)
            cnt = np.maximum(cnt, np.where(ok, inl, 0))
        best = int(cnt.max())
        o = int(cnt.argmax())
        n8 += bool(hits)
        n_pair6 += best >= 6
        print(f"{sheet} row {xr} ({r['section']} {r['x_value']}): 8-cell hits {sorted(hits)[:4]}; "
              f"best pair-test count {best} of {len(v)} at draw {o}")
    print(f"rows with an 8-cell hit: {n8}; rows with a pair-test count of 6 or more: {n_pair6}")


if __name__ == "__main__":
    main()
