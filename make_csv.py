"""Transcribe the replicate rows of the Source Data workbook (Supplementary Data 1) into
PMC9445095-magnetic-field-charge-transfer.csv.

Needs openpyxl and the workbook in sources/ (fetched from the article's supplementary files):
    python make_csv.py sources/41467_2022_32984_MOESM2_ESM.xlsx

A row is kept when cells B..P hold at least 10 numbers: the replicate rows of Figures 1c-1f, 2a-2e,
3a-3d and Supplementary Figures 3, 5 and 7. Instrument exports (Figure 2f, S2, S8-S11) are not
tabulated. Column names follow the workbook: `x` is the header of the first column (for example
"Magnetic field (T)"), `quantity` the header over the replicates, B..P are the replicate cells
(Excel column letters), then the workbook's own "Average" and "SD" columns (Q and R).
"""
import csv
import sys

import openpyxl

SKIP = {"Figure 2f", "Figure S2", "Figure S8", "Figure S9"}
OUT = "PMC9445095-magnetic-field-charge-transfer.csv"


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def main(path):
    wb = openpyxl.load_workbook(path, data_only=True)
    cols = [chr(ord("B") + i) for i in range(15)]
    header = ["sheet", "excel_row", "section", "x", "x_value", "quantity"] + cols + ["Average", "SD"]
    out = []
    for ws in wb:
        if ws.title in SKIP or ws.title.startswith("Figure S1"):
            continue
        section, x_name, quantity = "", "", ""
        for r in ws.iter_rows():
            v = [c.value for c in r]
            if isinstance(v[0], str) and all(c is None for c in v[1:16]):
                section = v[0].strip()
            if isinstance(v[0], str) and len(v) > 1 and isinstance(v[1], str):
                x_name, quantity = v[0].strip(), v[1].strip()
            rep = v[1:16]
            if sum(num(c) for c in rep) >= 10:
                avg = v[16] if len(v) > 16 else None
                sd = v[17] if len(v) > 17 else None
                out.append([ws.title, r[0].row, section, x_name, v[0] if v[0] is not None else "", quantity]
                           + [repr(c) if num(c) else "" for c in rep]
                           + [repr(avg) if num(avg) else "", repr(sd) if num(sd) else ""])
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(out)
    print(len(out), "rows written to", OUT)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "sources/41467_2022_32984_MOESM2_ESM.xlsx")
