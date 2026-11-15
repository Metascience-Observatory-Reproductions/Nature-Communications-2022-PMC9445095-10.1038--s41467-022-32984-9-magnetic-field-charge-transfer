"""Print the published-vs-generated table of the README (HTML) from compare.csv.

Run:  python readme_tables.py
"""
import csv

PICK = [("Figure 1d", 8, "Fe3O4, 0.5 T"), ("Figure 1e", 8, "Fe3O4, 0.5 T"), ("Figure 2a", 14, "field off, O2 0 mg/L"),
        ("Figure 2b", 19, "field on, O2 2.5 mg/L"), ("Figure 2e", 3, "Fe3O4, 293 K"), ("Figure 3a", 7, "field on"),
        ("Figure 3b", 4, "Immerse in DI water"), ("Figure 1c", 21, "SiO2, 0.2 T (draws skipped)")]
SHOW = ["B", "C", "D", "E", "P"]


def main():
    rows = {}
    with open("compare.csv", newline="") as f:
        for r in csv.DictReader(f):
            rows.setdefault((r["sheet"], int(r["excel_row"])), {})[r["cell"][0]] = r
    out = ['<table>', '<tr><th rowspan="2">sheet, row</th><th rowspan="2">what</th>'
           + "".join(f'<th colspan="2">cell {c}</th>' for c in SHOW) + "</tr>",
           "<tr>" + "<th>published</th><th>generated</th>" * len(SHOW) + "</tr>"]
    for sheet, xr, what in PICK:
        d = rows[(sheet, xr)]
        cells = "".join(f"<td>{float(d[c]['published']):.2f}</td><td>{float(d[c]['generated']):.2f}</td>" for c in SHOW)
        out.append(f"<tr><td>{sheet}, row {xr}</td><td>{what}</td>{cells}</tr>")
    out.append("</table>")
    print("\n".join(out))


if __name__ == "__main__":
    main()
