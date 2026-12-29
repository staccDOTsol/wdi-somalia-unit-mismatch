# World Bank silently broke 5 global tax aggregates for 8 years with a currency unit bug.

**Author:** Jarett Dunn (`@staccoverflow`)  
**Release:** `v1.0.0` (MIT License; World Bank WDI `2026-12-16` audit; AI-assisted analysis verified directly against official World Bank API JSON extracts)

## What Is Broken (Data-Pipeline Bug, Not Somalia)

In the December 16, 2026 World Bank **World Development Indicators (WDI)** release (`https://api.worldbank.org/v2/`), Somalia (`SOM`) has a **unit mismatch between GDP and fiscal numerators** for every year from **2017 through 2024**:

- `NY.GDP.MKTP.CN` (documented as current **local currency**, Somali shillings) is stored identically in **current U.S. dollars** (`NY.GDP.MKTP.CN / NY.GDP.MKTP.CD == 1.000000` for 2017-2024, `$7.585B` in 2017 to `$12.348B` in 2024).
- `GC.TAX.TOTL.CN`, `GC.REV.XGRT.CN`, and `GC.XPN.TOTL.CN` are stored in **Somali shillings** (`PA.NUS.FCRF = 23,097.99` SOS/USD in 2017; `null` for 2018-2024).
- Dividing shilling numerators by dollar GDP produces impossible ratios in the published API and contaminates five official World Bank aggregates as well as cross-country regressions.

| Entity / Code | Period | Tax / GDP (%) | Rev. / GDP (%) | Exp. / GDP (%) |
|---|---:|---:|---:|---:|
| `SOM` (API raw, 2017) | 2017 | 43,399.93 | 43,437.87 | 72,847.18 |
| `SOM` (FX-corrected, 2017) | 2017 | 1.88 | 1.88 | 3.15 |
| `SOM` (API peak) | 2023-24 | 61,004.93 | 84,106.15 | 167,202.88 |
| `XE` (HIPC) | 2018-20 | 492.51 | 591.56 | 1,191.50 |
| `ZH` (Africa E. & S.) | 2020-24 | 362.91 | 497.83 | 832.30 |
| `XL` (UN LDC) | 2018-21 | 305.27 | 388.64 | 477.81 |
| `XI` (IDA only) | 2018-21 | 293.89 | 365.81 | 779.34 |

- Official `1W` (World) `GC.TAX.TOTL.GD.ZS` jumps **`+2.83 pp`** between 2016 (`13.88%`) and 2017 (`16.71%`), remaining elevated through 2024 (`17.70%`). In our exact GDP-weighted reconstruction, removing `SOM` lowers global tax/GDP by `4.57` to `8.11 pp`.
- Uncorrected HC3 regression of tax/GDP on `ln(GDPpc PPP)` flips the Besley-Persson slope to **`-616.25`** (`SE = 623.68, p = 0.325, n = 142`); excluding `SOM` restores **`+1.44`** (`SE = 0.50, p = 0.0049, n = 141`).
- Also noted in the paper: Sudan (`SDN`) 1998-1999 shows `619.7%-638.7%` tax/GDP, and China 2005 prints `-15.84%` trade tax share.

## Note

This defect is strictly a **World Bank WDI data-pipeline currency-conversion error** and reflects in no way on Somalia or Somali fiscal reporting. Fixing it restores realistic ratios for Somalia and cleans five global/regional aggregates used in development economics and policy research.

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
