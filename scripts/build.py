"""Build data/ from archive/: first names given in France, by year of birth and sex.
    python3 scripts/build.py        (standard library only)
"""
import collections, csv, io, json, pathlib, unicodedata, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "data"
SEX = {"2": "girl", "1": "boy"}
FIRST = 1900
WELL_KNOWN = [("girl", "MARIE"), ("girl", "LOUISE"), ("girl", "NATHALIE"), ("girl", "STEPHANIE"), ("boy", "KEVIN"), ("girl", "EMMA")]


def stop(msg):
    raise SystemExit("build: " + msg)


def plain(name):
    """The name without its accents, to add KEVIN and KÉVIN together."""
    return "".join(c for c in unicodedata.normalize("NFD", name) if not unicodedata.combining(c))


def write(name, header, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(name, len(rows), "rows")


edition = json.load(open(ROOT / "archive" / "sources.json"))["files"][0]["edition"]
z = zipfile.ZipFile(ROOT / "archive" / "prenoms-nat_csv.zip")
raw = csv.reader(io.TextIOWrapper(z.open(z.namelist()[0]), encoding="utf-8-sig"), delimiter=";")
header = next(raw)
if [h.lower() for h in header] != ["sexe", "prenom", "periode", "valeur", "rang"]:
    stop(f"the columns have changed: {header}")
by = collections.defaultdict(list)
for sex, name, year, count, rank in raw:
    if sex not in SEX or not (year.isdigit() and FIRST <= int(year) <= edition):
        stop(f"unexpected sex or year: {sex} {name} {year}")
    if not name or "_" in name or name != name.strip():
        stop(f"unexpected name, perhaps a group of rare names: {name!r}")
    if int(count) < 5 or int(count) % 5:
        stop(f"{name} {year}: {count} is not a positive multiple of 5, so INSEE's rounding has changed")
    by[int(year), SEX[sex]].append((int(rank), name, int(count)))
for y in range(FIRST, edition + 1):
    for s in SEX.values():
        rows = sorted(by[y, s])
        if [r for r, _, _ in rows] != list(range(1, len(rows) + 1)) or len(rows) < 500:
            stop(f"{y} {s}: names are missing, the ranks have gaps")
        if len({n for _, n, _ in rows}) != len(rows):
            stop(f"{y} {s}: a name is listed twice")
        if any(a[2] < b[2] for a, b in zip(rows, rows[1:])):
            stop(f"{y} {s}: INSEE's ranks don't match the counts")
        by[y, s] = rows
    if not 300_000 <= sum(c for s in SEX.values() for _, _, c in by[y, s]) <= 1_000_000 and y not in (1915, 1916, 1917):
        stop(f"{y}: the total is out of range")

OUT.mkdir(exist_ok=True)
years = range(FIRST, edition + 1)
total = {k: sum(c for _, _, c in v) for k, v in by.items()}
share = lambda n, k: f"{100 * n / total[k]:.2f}"
write("top-ten-share.csv",
      ["year", "sex", "babies_counted", "different_names", "top_ten_babies", "top_ten_share_percent", "top_name", "top_name_count", "top_name_share_percent"],
      [(y, s, total[y, s], len(v), t, share(t, (y, s)), v[0][1], v[0][2], share(v[0][2], (y, s)))
       for y in years for s in SEX.values() for v in [by[y, s]] for t in [sum(c for _, _, c in v[:10])]])
write("top-ten-names.csv", ["year", "sex", "rank", "name", "count", "share_percent"],
      [(y, s, r, n, c, share(c, (y, s))) for y in years for s in SEX.values() for r, n, c in by[y, s][:10]])

known = []
for s, want in WELL_KNOWN:
    found = {y: [(n, c) for _, n, c in by[y, s] if plain(n) == want] for y in years}
    spell = collections.Counter()
    for v in found.values():
        for n, c in v:
            spell[n] += c
    if not spell:
        stop(f"{want} is not in the file")
    label = spell.most_common(1)[0][0]
    for y in years:
        c = sum(c for _, c in found[y]) or None
        known.append((y, label, s, c, share(c, (y, s)) if c else "", " + ".join(sorted(n for n, _ in found[y]))))
write("well-known-names.csv", ["year", "name", "sex", "count", "share_percent", "spellings"], known)
for s in SEX.values():
    write(f"{s}s-names.csv", ["year", "sex", "name", "rank", "count"], [(y, s, n, r, c) for y in years for r, n, c in by[y, s]])
