"""Print the figures quoted in README.md, datapackage.json and the chart titles, from data/.
    python3 scripts/facts.py
"""
import csv, pathlib

DATA = pathlib.Path(__file__).resolve().parent.parent / "data"
read = lambda n: list(csv.DictReader(open(DATA / n, encoding="utf-8")))
share = {(int(r["year"]), r["sex"]): r for r in read("top-ten-share.csv")}
new = max(y for y, _ in share)
for y in (1900, 1945, 1946, 1965, 2000, new):
    for s in ("girl", "boy"):
        print(y, s, {k: v for k, v in share[y, s].items() if k not in ("year", "sex")})
for s in ("girl", "boy"):
    v = {y: float(r["top_ten_share_percent"]) for (y, x), r in share.items() if x == s}
    print(s, "top-ten share: highest", max(v.items(), key=lambda i: i[1]), "lowest", min(v.items(), key=lambda i: i[1]))
    runs = []
    for y in range(1900, new + 1):
        t = share[y, s]["top_name"]
        if runs and runs[-1][0] == t:
            runs[-1][2] = y
        else:
            runs.append([t, y, y])
    print(s, "top names:", runs)
    print(s, "most different names:", max((int(r["different_names"]), y) for (y, x), r in share.items() if x == s))
print("babies counted, boys and girls:", {y: sum(int(share[y, s]["babies_counted"]) for s in ("girl", "boy")) for y in (1900, 1920, 1945, 1946, 1993, 1994, new)})
known = {}
for r in read("well-known-names.csv"):
    known.setdefault(r["name"], {})[int(r["year"])] = int(r["count"] or 0)
for n, v in known.items():
    print(n, "peak", max(v.items(), key=lambda i: i[1]), {y: v[y] for y in (1900, 1901, 1960, 1966, 1970, 1974, 1980, 1991, 2006, new)},
          "low since 1946", min((c, y) for y, c in v.items() if y >= 1946))
rows = {}
for s in ("girl", "boy"):
    for r in read(f"{s}s-names.csv"):
        if r["name"] in ("CAMILLE", "KEVIN", "KÉVIN", "LOUISE") or (r["name"] == "GABRIEL" and s == "boy"):
            rows[r["name"], s, int(r["year"])] = (int(r["count"]), int(r["rank"]))
for y in (1900, 1950, 1977, 1990, 2000, 2020, new):
    print("Camille", y, "girls", rows.get(("CAMILLE", "girl", y)), "boys", rows.get(("CAMILLE", "boy", y)))
print("Camille, years with more girls than boys:", [y for y in range(1900, new + 1) if rows.get(("CAMILLE", "girl", y), (0,))[0] > rows.get(("CAMILLE", "boy", y), (0,))[0]])
print("Kevin 1991, by spelling:", rows["KEVIN", "boy", 1991], rows["KÉVIN", "boy", 1991])
print("Louise and Gabriel", new, rows["LOUISE", "girl", new], rows["GABRIEL", "boy", new], "Louise 1970", rows["LOUISE", "girl", 1970])
