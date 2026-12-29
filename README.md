# World Bank silently broke 5 global tax aggregates for 8 years with a currency unit bug.

**Author:** Jarett Dunn (`@staccoverflow`)  
**Release:** `v1.0.1` (MIT License; World Bank WDI `2026-12-16` audit; AI-assisted analysis verified directly against official World Bank API JSON extracts)

## Against Their Own Stated Mission

The World Bank says its mission is *"to end extreme poverty and boost shared prosperity on a livable planet"* (and its vision is *"a world free of poverty on a livable planet"*).

For **8 straight years (2017 to 2024)**, its own main public database mixed up US dollars and Somali shillings in one cell for Somalia. Nobody caught it. Because those numbers get rolled into the Bank's summary tables, the mistake broke the tax and spending stats for **the poorest countries on Earth**, including the World Bank's own poorest-country lending group (**IDA-only**, `XI`), **HIPC** (`XE`), **UN Least Developed Countries** (`XL`), **Africa Eastern and Southern** (`ZH`), and **the World** (`1W`).

In plain numbers:
- Somalia's tax-to-GDP shows up as **43,400% to 61,005%** instead of **about 1.9%** in 2017 (roughly **23,098 times too high**).
- The **HIPC** debt-relief group looks like its governments spend **1,192%** of everything their economies produce.
- The **official World tax-to-GDP line** jumped up **2.83 percentage points** in a single year (2016 to 2017, from `13.88%` to `16.71%`). If you average all countries that report tax each year (weighted by economy size), Somalia's bug alone adds **4.57 to 8.11 percentage points** every single year from 2017 to 2024 (**5.78 points per year on average**: `4.57, 5.58, 5.78, 4.92, 5.04, 5.38, 6.86, 8.11`).
- Any researcher or policymaker who plugs the raw World Bank numbers into a standard chart gets the **exact opposite** of reality: it makes richer countries look like they collect way *less* tax than poorer ones.

*(This measures errors in published World Bank data, not whether internal loan payouts used these exact tables.)*

## Who Was Misrepresented and How Badly

In the December 16, 2026 World Bank **World Development Indicators (WDI)** release (`https://api.worldbank.org/v2/`), `SOM` `NY.GDP.MKTP.CN` (documented as Somali shillings) is stored in **U.S. dollars** (`CN / CD == 1.000000`, 2017-2024), while `GC.*.CN` are stored in **Somali shillings** (`PA.NUS.FCRF = 23,097.99` SOS/USD in 2017; `null` for 2018-2024). That single World Bank pipeline bug misrepresented:

| Who | Period | Published Wrong Number | Real / Clean Comparison |
|---|---:|---|---|
| **Somalia (`SOM`)** | 2017-2024 | Tax `43,399.93%` -> `61,004.93%`, Rev `43,437.87%` -> `84,106.15%`, Exp `72,847.18%` -> `167,202.88%` | 2017 FX-corrected: **`1.88%` / `1.88%` / `3.15%`** (`23,098x` inflation) |
| **HIPC (`XE`)** | 2018-2020 | Tax `492.51%`, Rev `591.56%`, Exp `1,191.50%` of GDP | Should be ~`10%-30%` range |
| **Africa E. & S. (`ZH`)** | 2020-2024 | Tax `362.91%`, Rev `497.83%`, Exp `832.30%` of GDP | Should be ~`10%-30%` range |
| **UN LDCs (`XL`)** | 2018-2021 | Tax `305.27%`, Rev `388.64%`, Exp `477.81%` of GDP | Should be ~`10%-30%` range |
| **IDA-only (`XI`)** | 2018-2021 | Tax `293.89%`, Rev `365.81%`, Exp `779.34%` of GDP | Should be ~`10%-30%` range |
| **The World (`1W`)** | 2016-2024 | Official `1W` tax/GDP jumps **`+2.83 pp`** (`13.88%` -> `16.71%`; `17.70%` in 2024) | Removing `SOM` cuts our GDP-weighted reconstruction by **`4.57`-`8.11 pp`** |
| **Cross-country regressions** | Raw WDI | Tax-vs-`ln(GDPpc)` HC3 slope **`-616.25`** (`p = 0.325`, rev `-878.55`, exp `-1,693.83`) | Clean (`n = 141`): **`+1.44`** (`p = 0.0049`) |

Also noted in the paper: Sudan (`SDN`) 1998-1999 shows `619.7%-638.7%` tax/GDP, and China 2005 prints `-15.84%` trade tax share.

## Reproduce

```bash
python3 verify_somalia_wdi.py          # verifies bundled 2026-12-16 API JSON snapshots
python3 verify_somalia_wdi.py --live   # also checks live api.worldbank.org/v2/
sha256sum -c SHA256SUMS.txt
```

## Files

- `somalia_wdi_unit_mismatch_audit.pdf` / `.tex`: 5-page audit paper (`ems-journal-jems.sty` format)
- `verify_somalia_wdi.py`: standalone pure-Python verifier (offline + `--live`)
- `data/som_*.json` and `data/results_218_tax.json`: exact World Bank API JSON snapshots and regression summary
- `SHA256SUMS.txt`: SHA-256 checksums for all release artifacts

## Recommended Fix

Convert `SOM` `NY.GDP.MKTP.CN` (2017-2024) into Somali shillings (or divide `GC.*.CN` by the official SOS/USD exchange rate, matching the `NY.GDP.MKTP.CD` currency basis), fill or document `PA.NUS.FCRF` for 2018-2024, and recompute aggregates `1W`, `XE`, `ZH`, `XL`, and `XI` for `GC.TAX.TOTL.GD.ZS`, `GC.REV.XGRT.GD.ZS`, and `GC.XPN.TOTL.GD.ZS`.

## Disclosure

Prepared with AI assistance; all numbers checked directly against the bundled World Bank API JSON extracts. Reported to World Bank Open Data (`data@worldbank.org`).
