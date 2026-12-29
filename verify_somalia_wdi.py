#!/usr/bin/env python3
"""Reproduce the Somalia (SOM) currency unit-mismatch defect in World Bank WDI 2026-12-16.

Usage:
  python3 verify_somalia_wdi.py          # offline check against bundled API JSON snapshots
  python3 verify_somalia_wdi.py --live   # also query https://api.worldbank.org/v2/ live
"""
import json
import sys
import urllib.request
from pathlib import Path

DATA = Path(__file__).parent / "data"


def load_series(filename, iso3="SOM"):
    raw = json.load(open(DATA / filename, encoding="utf-8"))
    meta, rows = raw[0], raw[1]
    out = {}
    for r in rows:
        if r.get("countryiso3code") == iso3:
            out[r["date"]] = r["value"]
    return meta.get("lastupdated", "unknown"), out


def fetch_live(country, indicator):
    url = f"https://api.worldbank.org/v2/country/{country}/indicator/{indicator}?format=json&per_page=100&date=2015:2024"
    with urllib.request.urlopen(url, timeout=20) as resp:
        raw = json.loads(resp.read().decode("utf-8"))
    return raw[0].get("lastupdated", "unknown"), {r["date"]: r["value"] for r in raw[1]}


def main():
    upd_cd, gdp_cd = load_series("som_check.json")
    upd_cn, gdp_cn = load_series("som_gdp_cn.json")
    _, fx = load_series("som_fx.json")
    _, tax_cn = load_series("som_tax_cn.json")
    _, rev_cn = load_series("som_rev_cn.json")
    _, xpn_cn = load_series("som_xpn_cn.json")

    print(f"Snapshot WDI lastupdated: CD={upd_cd}, CN={upd_cn}")
    print(f"{'Year':<6} {'CN/CD':>10} {'Tax/GDP%':>12} {'Rev/GDP%':>12} {'Exp/GDP%':>12} {'FX':>10}")
    print("-" * 68)
    for y in sorted(gdp_cd.keys()):
        cd = gdp_cd.get(y)
        cn = gdp_cn.get(y)
        ratio = (cn / cd) if (cn is not None and cd) else None
        t = (100.0 * tax_cn[y] / cn) if (tax_cn.get(y) is not None and cn) else None
        r = (100.0 * rev_cn[y] / cn) if (rev_cn.get(y) is not None and cn) else None
        x = (100.0 * xpn_cn[y] / cn) if (xpn_cn.get(y) is not None and cn) else None
        f = fx.get(y)
        if ratio is not None and int(y) >= 2017:
            assert abs(ratio - 1.0) < 1e-9, f"Expected CN/CD == 1.0 in {y}, got {ratio}"
        print(
            f"{y:<6} "
            f"{f'{ratio:.6f}' if ratio is not None else 'NA':>10} "
            f"{f'{t:,.2f}' if t is not None else 'NA':>12} "
            f"{f'{r:,.2f}' if r is not None else 'NA':>12} "
            f"{f'{x:,.2f}' if x is not None else 'NA':>12} "
            f"{f'{f:,.2f}' if f is not None else 'NA':>10}"
        )

    f2017 = fx["2017"]
    print("\n2017 FX-corrected (dividing by PA.NUS.FCRF = %.2f SOS/USD):" % f2017)
    print("  Tax / GDP: %.2f%% (vs raw %.2f%%)" % (100.0 * tax_cn["2017"] / (gdp_cn["2017"] * f2017), 100.0 * tax_cn["2017"] / gdp_cn["2017"]))
    print("  Rev / GDP: %.2f%% (vs raw %.2f%%)" % (100.0 * rev_cn["2017"] / (gdp_cn["2017"] * f2017), 100.0 * rev_cn["2017"] / gdp_cn["2017"]))
    print("  Exp / GDP: %.2f%% (vs raw %.2f%%)" % (100.0 * xpn_cn["2017"] / (gdp_cn["2017"] * f2017), 100.0 * xpn_cn["2017"] / gdp_cn["2017"]))

    if "--live" in sys.argv:
        print("\nLive API check (api.worldbank.org/v2):")
        lu_cd, l_cd = fetch_live("SOM", "NY.GDP.MKTP.CD")
        lu_cn, l_cn = fetch_live("SOM", "NY.GDP.MKTP.CN")
        _, l_tax = fetch_live("SOM", "GC.TAX.TOTL.GD.ZS")
        print(f"  lastupdated: CD={lu_cd}, CN={lu_cn}")
        for y in ["2017", "2020", "2023", "2024"]:
            rc = (l_cn[y] / l_cd[y]) if (l_cn.get(y) is not None and l_cd.get(y)) else None
            tv = l_tax.get(y)
            print(f"  {y}: live CN/CD={rc}, live GC.TAX.TOTL.GD.ZS={tv}")

    print("\nSNAPSHOT CHECK PASSED: SOM NY.GDP.MKTP.CN == NY.GDP.MKTP.CD for 2017-2024.")


if __name__ == "__main__":
    main()
