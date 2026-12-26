#!/usr/bin/env python3
"""Consumer confidence and economic sentiment in 33 European countries, by month, from the European Commission's
business and consumer surveys, as published by Eurostat (tables ei_bsco_m and ei_bssi_m_r2).

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
Python standard library only.
"""
import csv, datetime, gzip, io, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
API = "https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/"
# consumer confidence: balance of answers, adjusted for the season; sentiment: the Economic Sentiment Indicator, average 100
TABLES = {"confidence": ("ei_bsco_m/M.BS-CSMCI.SA.BAL.?format=TSV", "ei_bsco_m-confidence.tsv.gz", "freq,indic,s_adj,unit,geo", "M,BS-CSMCI,SA,BAL"),
          "sentiment": ("ei_bssi_m_r2/M.BS-ESI-I.SA.?format=TSV", "ei_bssi_m_r2-esi.tsv.gz", "freq,indic,s_adj,geo", "M,BS-ESI-I,SA")}
# Eurostat code: (our code, name)
GEO = {"EU27_2020": ("EU27", "European Union"), "EA21": ("EA21", "Euro area"), "AL": ("AL", "Albania"), "AT": ("AT", "Austria"), "BE": ("BE", "Belgium"), "BG": ("BG", "Bulgaria"), "CY": ("CY", "Cyprus"), "CZ": ("CZ", "Czechia"), "DE": ("DE", "Germany"), "DK": ("DK", "Denmark"), "EE": ("EE", "Estonia"), "EL": ("GR", "Greece"),
       "ES": ("ES", "Spain"), "FI": ("FI", "Finland"), "FR": ("FR", "France"), "HR": ("HR", "Croatia"), "HU": ("HU", "Hungary"), "IE": ("IE", "Ireland"), "IT": ("IT", "Italy"), "LT": ("LT", "Lithuania"), "LU": ("LU", "Luxembourg"), "LV": ("LV", "Latvia"), "ME": ("ME", "Montenegro"), "MK": ("MK", "North Macedonia"), "MT": ("MT", "Malta"), "NL": ("NL", "Netherlands"), "PL": ("PL", "Poland"),
       "PT": ("PT", "Portugal"), "RO": ("RO", "Romania"), "RS": ("RS", "Serbia"), "SE": ("SE", "Sweden"), "SI": ("SI", "Slovenia"), "SK": ("SK", "Slovakia"), "TR": ("TR", "Turkey"), }
LEFT_OUT = {"EA20"}   # older make-up of the euro area
GAPS = {("IT", "2020-04"), *(("LV", f"{y}-{m:02d}") for y, m in [(2000, n) for n in range(4, 13)] + [(2001, n) for n in range(1, 5)])}   # no survey
live = "--offline" not in sys.argv; V = {}
for t, (path, raw, head, fixed) in TABLES.items():
    f = ROOT / "archive" / raw
    if live:
        for i in range(5):
            try: b = urllib.request.urlopen(urllib.request.Request(API + path, headers={"User-Agent": "DataHub (+https://datahub.io)"}), timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        b = gzip.decompress(b) if b[:2] == b"\x1f\x8b" else b; assert b.startswith(head.encode()) and b.count(b"\n") > 30, ("not the table", t, b[:200]); f.write_bytes(gzip.compress(b, 9, mtime=0)); time.sleep(2)
    r = csv.reader(io.TextIOWrapper(gzip.open(f), "utf-8"), delimiter="\t"); h = next(r); assert h[0] == head + "\\TIME_PERIOD", h[0]
    for line in r:
        key, geo = line[0].rsplit(",", 1); assert key == fixed and (t, geo) not in V, line[0]; V[t, geo] = {}
        for p, v in zip(h[1:], line[1:]):
            v = v.split()
            if v and v[0] != ":":
                V[t, geo][p.strip()] = float(v[0])
got = {g for t, g in V if t == "confidence"}; assert got == set(GEO) | LEFT_OUT, ("countries changed", got ^ (set(GEO) | LEFT_OUT))
num = lambda m: int(m[:4]) * 12 + int(m[5:]); rows = []
for g, (code, name) in sorted(GEO.items(), key=lambda t: (t[1][0] not in ("EU27", "EA21"), t[1][1])):
    c, s = V["confidence", g], V.get(("sentiment", g), {}); k = sorted(c); have = {num(m) for m in k} | {num(m) for h, m in GAPS if h == code}
    assert have >= set(range(num(k[0]), num(k[-1]) + 1)), ("month missing", g)
    assert all(-100 < v < 60 for v in c.values()) and all(25 < s[m] < 150 for m in k if m in s), ("not plausible", g)
    if live and code in ("EU27", "EA21", "DE", "FR", "IT", "ES", "PL"): assert (datetime.date.today() - datetime.date.fromisoformat(k[-1] + "-01")).days <= 110, ("source has stopped", g, k[-1])
    for m in k: rows.append({"month": m + "-01", "country_code": code, "country": name, "consumer_confidence": f"{c[m]:.1f}", "economic_sentiment": f"{s[m]:.1f}" if m in s else ""})
with open(ROOT / "data" / "monthly.csv", "w", newline="") as h: w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows), "rows,", len(GEO), "areas, to", max(x["month"] for x in rows))
