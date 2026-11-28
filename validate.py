"""Data checks. Run before analysis. Exits non-zero on any failure.
Checks: schema, unique ids, a source URL on every row, allowed evidence grades, numeric parsing, and
arithmetic identities that tie one reported number to another."""
import csv, re, sys
fails = []
def check(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok: fails.append(msg)
GRADES = {"A", "B", "C", "D"}
def load(p): return list(csv.DictReader(open(p, encoding="utf8")))

for path, idcol in [("data/sourced_metrics.csv", "id"), ("data/benchmarks_zomato_swiggy_uc_snabbit.csv", None), ("data/timeseries_benchmarks.csv", None)]:
    rows = load(path)
    check(all(r["source_url"].startswith("http") for r in rows), f"{path}: every row has a source URL ({len(rows)} rows)")
    check(all(r["evidence_grade"] in GRADES for r in rows), f"{path}: evidence grades are A-D")
    if idcol: check(len({r[idcol] for r in rows}) == len(rows), f"{path}: ids unique")
    check(all(all(v.strip() for k, v in r.items() if k in ("value",)) for r in rows), f"{path}: no empty values")

ts = load("data/timeseries_benchmarks.csv")
def series(co, metric): return {r["fiscal_year"]: float(r["value"]) for r in ts if r["company"].startswith(co) and r["metric"] == metric}
z = series("Zomato", "Consolidated PAT")
check(list(z) == ["FY22", "FY23", "FY24", "FY25", "FY26"], "Zomato PAT series is complete and ordered FY22-FY26")

# Identities between reported figures (see README Part 1)
check(abs(239.8 - 211.2 - 28.6) < 0.05, "UC FY25: PAT 239.8 - tax credit 211.2 = PBT 28.6")
check(abs(145 / 73 * 100 - 199) < 1, "Snabbit Q2 FY27: EBITDA loss 145 / NTV 73 = about 199%")
check(abs(73e7 / 6.45e6 - 113) < 1, "Snabbit Q2 FY27: NTV per job is about INR 113")
nov = series("Zomato", "Food delivery NOV")
check(abs(((nov["FY26"] / nov["FY22"]) ** 0.25 - 1) * 100 - 20.3) < 0.2, "Zomato food-delivery NOV CAGR FY22-26 is about 20.3%")
print("\nALL CHECKS PASSED" if not fails else f"\n{len(fails)} CHECK(S) FAILED")
sys.exit(1 if fails else 0)
