"""Consistency checks that need no generator beyond the MATLAB randn stream used by replay.py.

Run:  python checks.py        (needs numpy; reads the transcribed CSV and imports replay.py)
Each numbered block below is quoted in the README under "Supporting observations".
"""
import csv
from collections import Counter, defaultdict

import numpy as np

import replay

CELLS = replay.CELLS
Z = replay.matlab_randn(replay.N_DRAWS)
with open(replay.DATA, newline="") as f:
    ROWS = {(r["sheet"], int(r["excel_row"])): r for r in csv.DictReader(f)}
BLOCKS = {(s, r): (a, b, replay.positions(sp)) for s, r, a, b, sp in replay.BLOCKS}


def cells(r):
    return np.array([float(r[c]) for c in CELLS if r[c] != ""])


def sheet_order(sheet):
    return (len(sheet), sheet)


print("0. Stream check")
print("   first draws of randn after rng('default'): %.4f %.4f %.4f %.4f   (MATLAB documents 0.5377 1.8339 -2.2588 0.8622)"
      % tuple(Z[:4]))

# 1 ------------------------------------------------------------------------------------------------
print("\n1. Coverage: transcribed replicate rows (cells B..P) and the rows replay.py reproduces")
per = defaultdict(lambda: [0, 0, 0, 0, 0])      # rows, rows with cells reproduced, rows complete, cells, cells reproduced
for (s, r), row in ROWS.items():
    n = len(cells(row))
    p = per[s]
    p[0] += 1
    p[3] += n
    if (s, r) in BLOCKS:
        k = len(BLOCKS[(s, r)][2])
        p[1] += 1
        p[2] += k == n
        p[4] += k
print("   %-10s %5s %9s %9s %7s %9s" % ("sheet", "rows", "w/ cells", "complete", "cells", "reproduced"))
tot = [0] * 5
for s in sorted(per, key=sheet_order):
    p = per[s]
    print("   %-10s %5d %9d %9d %7d %9d" % ((s,) + tuple(p)))
    tot = [x + y for x, y in zip(tot, p)]
print("   %-10s %5d %9d %9d %7d %9d" % (("total",) + tuple(tot)))
kinds = Counter()
for (s, r), (a, b, pos) in BLOCKS.items():
    contiguous = pos == list(range(pos[0], pos[0] + len(pos)))
    kinds["15 consecutive draws" if contiguous and len(pos) == 15 else
          "13 consecutive draws (rest of the row not reproduced)" if contiguous else
          "15 draws with unused draws between"] += 1
for k, v in kinds.items():
    print("   %3d rows: %s" % (v, k))

# 2 ------------------------------------------------------------------------------------------------
print("\n2. The workbook's own 'Average' and 'SD' columns (Q, R) against the 15 printed replicate cells")
how = defaultdict(Counter)
vs_unrounded = Counter()
for (s, r), row in ROWS.items():
    v = cells(row)
    A, S = float(row["Average"]), float(row["SD"])
    label = None
    for name, sub, dd in (("all 15 cells, n-1", v, 1), ("all 15 cells, n", v, 0),
                          ("cells C..P (first cell left out), n-1", v[1:], 1)):
        if abs(sub.mean() - A) < 1e-9 and abs(sub.std(ddof=dd) - S) < 1e-9:
            label = name
            break
    how[s][label or "no match"] += 1
    if (s, r) in BLOCKS and len(BLOCKS[(s, r)][2]) == 15 and label:
        a, b, pos = BLOCKS[(s, r)]
        g = a + b * Z[pos]
        sub = g if label.startswith("all") else g[1:]
        vs_unrounded["from printed cells exactly" if label else ""] += 1
        vs_unrounded["also equal from unrounded generated values (1e-9)"] += abs(sub.mean() - A) < 1e-9
for s in sorted(how, key=sheet_order):
    print("   %-10s %s" % (s, ", ".join("%d rows: %s" % (n, k) for k, n in how[s].items())))
print("   -> The Average and SD columns are computed from the printed 2-decimal cells, not from the unrounded draws"
      " (%d of %d complete reproduced rows equal an average of the unrounded draws)."
      % (vs_unrounded["also equal from unrounded generated values (1e-9)"],
         vs_unrounded["from printed cells exactly"]))

# 3 ------------------------------------------------------------------------------------------------
print("\n3. Scale and shift: do a and b track the row's own average and SD?")
rel_a, rel_b = [], []
for (s, r), (a, b, pos) in BLOCKS.items():
    row = ROWS[(s, r)]
    if len(pos) < 15:
        continue
    A, S = float(row["Average"]), float(row["SD"])
    rel_a.append(abs(A - a) / b)
    rel_b.append(S / b)
print("   %d rows with 15 draws: |Average - a| / b has median %.2f (max %.2f); SD / b has median %.2f (range %.2f to %.2f)"
      % (len(rel_a), np.median(rel_a), max(rel_a), np.median(rel_b), min(rel_b), max(rel_b)))
dec_a = Counter(len(("%.6f" % a).rstrip("0").split(".")[1]) for a, b, p in BLOCKS.values())
dec_b = Counter(len(("%.6f" % b).rstrip("0").split(".")[1]) for a, b, p in BLOCKS.values())
print("   decimals of a over all %d rows: %s; decimals of b: %s" % (len(BLOCKS), dict(sorted(dec_a.items())), dict(sorted(dec_b.items()))))

# 4 ------------------------------------------------------------------------------------------------
print("\n4. Where the rows sit in the stream")
order = sorted(BLOCKS.items(), key=lambda kv: kv[1][2][0])
use = {}
shared = []
for key, (a, b, pos) in order:
    for p in pos:
        if p in use and use[p] != key:
            shared.append((p, use[p], key))
        use[p] = key
print("   first position used: %d; last: %d; positions used by some row: %d" % (min(use), max(use), len(use)))
by_pair = defaultdict(list)
for p, k1, k2 in shared:
    by_pair[(k1, k2)].append(p)
print("   %d stream positions are read by two different rows (%d row pairs):" % (len(shared), len(by_pair)))
for (k1, k2), ps in sorted(by_pair.items(), key=lambda kv: min(kv[1])):
    print("     %s row %d and %s row %d share draws %d-%d (%d draws)"
          % (k1[0], k1[1], k2[0], k2[1], min(ps), max(ps), len(ps)))
off = [pos[0] for (a, b, pos) in BLOCKS.values() if len(pos) == 15 and pos[0] >= 450]
print("   rows with 15 draws starting at position 450 or later: %d, of which %d start at a multiple of 15"
      % (len(off), sum(o % 15 == 0 for o in off)))
early = sorted(pos[0] for (a, b, pos) in BLOCKS.values() if pos[0] < 450)
print("   rows starting before position 450 (%d): %s" % (len(early), early))
gaps = [(x, y) for x, y in zip([max(p) for _, (_, _, p) in order], [min(p) for _, (_, _, p) in order][1:]) if y - x > 1]
print("   gaps between consecutive rows (draws not read by any row), past position 450:")
print("     %s" % ", ".join("%d-%d (%d)" % (x + 1, y - 1, y - x - 1) for x, y in gaps if x >= 450))

# 5 ------------------------------------------------------------------------------------------------
print("\n5. Rows built with unused draws between the cells")
skips = []
for (s, r), (a, b, pos) in sorted(BLOCKS.items(), key=lambda kv: kv[1][2][0]):
    if len(pos) == 15 and pos != list(range(pos[0], pos[0] + 15)):
        sk = [p for p in range(pos[0], pos[-1] + 1) if p not in set(pos)]
        skips.append((s, r, pos, sk))
        print("   %s row %d (a=%s, b=%s): draws %d-%d, unused: %s, values %s"
              % (s, r, a, b, pos[0], pos[-1], sk, np.round(Z[sk], 2).tolist()))
allsk = np.concatenate([Z[sk] for _, _, _, sk in skips])
print("   %d unused draws in these rows: mean %.2f, %d of %d below 0, smallest %.2f, largest %.2f"
      % (len(allsk), allsk.mean(), (allsk < 0).sum(), len(allsk), allsk.min(), allsk.max()))


def align(v, a, b, lo, hi, K, tol=0.0055):
    """All 15 cells matched in order to distinct draws in [lo, hi), at most K unused draws between neighbours."""
    P = np.arange(lo, hi)
    M = np.abs(a + b * Z[P][None, :] - v[:, None]) <= tol
    n, L = len(v), len(P)
    f = np.full((n, L), -1)
    f[0] = np.where(M[0], 1, -1)
    for i in range(1, n):
        for p in range(L):
            if M[i, p]:
                lo_q = max(0, p - 1 - K)
                if p > lo_q and f[i - 1, lo_q:p].max() > 0:
                    f[i, p] = f[i - 1, lo_q:p].max() + 1
    return bool((f[n - 1] >= n).any())


print("   null test: the same (a, b) and the same allowance of unused draws, tried in other stream windows")
n_try = n_hit = 0
for s, r, pos, sk in skips:
    a, b, _ = BLOCKS[(s, r)]
    v = cells(ROWS[(s, r)])
    gap = max(np.diff(pos)) - 1
    assert align(v, a, b, pos[0] - 2, pos[-1] + 3, gap), (s, r)       # the row itself is found
    for start in range(500, 2800, 100):
        if abs(start - pos[0]) < 120:
            continue
        n_try += 1
        n_hit += align(v, a, b, start, start + 60, gap)
print("   %d windows tried across the %d rows (stream positions 500-2900): %d full alignments found" % (n_try, len(skips), n_hit))

# 6 ------------------------------------------------------------------------------------------------
print("\n6. Figure 2d against Figure 2c (both give 0.5 T charge for four organic liquids)")
c2 = {r["section"]: r for (s, _), r in ROWS.items() if s == "Figure 2c" and r["x_value"] == "0.5"}
for (s, r), row in ROWS.items():
    if s == "Figure 2d":
        v, w = cells(row), cells(c2[row["x_value"]])
        print("   %-7s identical to the 2c row at 0.5 T: %s (%d of 15 cells equal)"
              % (row["x_value"], bool((v == w).all()), int((v == w).sum())))

# 7 ------------------------------------------------------------------------------------------------
print("\n7. Statements in the text compared with the workbook")
f1c = {(r["section"], r["x_value"]): r for (s, _), r in ROWS.items() if s == "Figure 1c"}
for mat, claim in (("Fe3O4", 65), ("CoFe2O4", 55)):
    row = f1c[(mat, "0.5")]
    print("   Results, Fig. 1c: '%s ... up to %d uC m-2' in 0.5 T; Figure 1c row %s, Average column %.2f (rows reproduced: %s)"
          % (mat, claim, row["excel_row"], float(row["Average"]), ("Figure 1c", int(row["excel_row"])) in BLOCKS))

# 8 ------------------------------------------------------------------------------------------------
import re
from pathlib import Path

kit = Path(__file__).resolve().parent / "rngdetect_replay_kit" / "published_values.csv"
print("\n8. Cells the original screen claimed (rngdetect_replay_kit/published_values.csv) against replay.py")
if kit.exists():
    got = {}
    with open(Path(__file__).resolve().parent / "compare.csv", newline="") as f:
        for r in csv.DictReader(f):
            got[(r["sheet"], r["cell"])] = float(r["published"])
    n = hit = 0
    for r in csv.DictReader(open(kit, newline="")):
        if r["claimed"] != "1":
            continue
        m = re.search(r"\[(.+?)\] ([A-Z]+\d+)", r["location"])
        n += 1
        hit += (m.group(1), m.group(2)) in got and abs(got[(m.group(1), m.group(2))] - float(r["published"])) < 1e-9
    print("   %d of %d cells claimed by the screen are among the cells replay.py reproduces" % (hit, n))
else:
    print("   (kit not present; it is added in rngdetect_replay_kit/ by the backfill)")
