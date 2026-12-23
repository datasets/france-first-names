"""Download INSEE's national file of first names (fichier des prénoms).
    python3 scripts/fetch.py        (standard library only)

Reads INSEE's page for the newest national file, checks its year against INSEE's data catalogue, and writes
archive/prenoms-nat_csv.zip and archive/sources.json.
"""
import datetime, hashlib, io, json, pathlib, re, time, urllib.request, zipfile

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
SITE = "https://www.insee.fr"
PAGE = SITE + "/fr/statistiques/8595130"
CATALOGUE = "https://api.insee.fr/melodi/catalog/DS_PRENOM"


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=120) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


links = re.findall(r'href="([^"]*/prenoms-(\d{4})-nat_csv\.zip)"', get(PAGE).decode("utf-8", "replace"))
if not links:
    raise SystemExit("fetch: INSEE's page no longer links to a national CSV file")
link, year = max(links, key=lambda x: x[1])
cat = json.loads(get(CATALOGUE))
newest = cat["temporal"]["endPeriod"][:4]
if newest > year:
    raise SystemExit(f"fetch: INSEE's catalogue has {newest}, but {PAGE} stops at {year}. The page has probably moved: update PAGE")
body = get(SITE + link)
names = zipfile.ZipFile(io.BytesIO(body)).namelist()
if names != [f"prenoms-{year}-nat.csv"]:
    raise SystemExit(f"fetch: unexpected files in the zip: {names}")
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "prenoms-nat_csv.zip").write_bytes(body)
(ARCHIVE / "sources.json").write_text(json.dumps({
    "retrieved": datetime.date.today().isoformat(), "userAgent": UA,
    "files": [{"name": "prenoms-nat_csv.zip", "url": SITE + link, "page": PAGE, "edition": int(year), "bytes": len(body),
               "updatedByInsee": cat["modified"][:10], "sha256": hashlib.sha256(body).hexdigest()}]}, indent=2) + "\n")
print(len(body), "bytes, edition", year, ", updated by INSEE", cat["modified"][:10])
