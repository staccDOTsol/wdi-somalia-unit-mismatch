# World Bank silently broke 5 global tax aggregates for 8 years with a currency unit bug.

**Author:** Jarett Dunn (`@staccoverflow`)  
**Release:** `v1.1.0` (MIT License; World Bank WDI `2026-12-16` exhaustive bloom across `217` countries, `79` aggregates, and ALL `8` `GC.*.GD.ZS` fiscal indicators; AI-assisted analysis verified directly against live `api.worldbank.org/v2`)

## Against Their Own Stated Mission

The World Bank says its mission is *"to end extreme poverty and boost shared prosperity on a livable planet"* (and its vision is *"a world free of poverty on a livable planet"*).

Its flagship **World Bank Group Scorecard & `IDA21` KPI** tracks: *"Countries with tax revenues-to-GDP ratio **at or below 15%** (incl. social contributions) that have increased collections, considering equity."*

For **8 straight years (2017 to 2024)**, its own main public database mixed up US dollars and Somali shillings in one cell for Somalia (`CN/CD = 1.000000`). That mistake poisoned **ALL 8 of 8** `GC.*.GD.ZS` fiscal-to-GDP indicators in WDI and **7 official multi-country aggregates**, including making **all three believable global/borrower lines magically jump from *below* `15%` in 2016 to *above* `15%` in 2017**:

- **Low & middle income (`XO`/`LMY`):** `11.27%` (`2016`) -> **`19.15%` (`2017`, `+7.87 pp` / +70%)** -> **`23.64%` (`2024`)**.
- **IDA & IBRD total (`ZT`/`IBT`, all World Bank borrowers):** `11.41%` (`2016`) -> **`18.43%` (`2017`, `+7.01 pp` / +61%)** -> **`22.25%` (`2024`)**.
- **World (`1W`/`WLD`):** tax `13.88%` (`2016`) -> **`16.71%` (`2017`, `+2.83 pp`)** -> **`17.70%` (`2024`)**; spending `26.55%` -> **`30.96%` (`+4.40 pp`)** -> **`42.77%` (`2020`)**. *(In our reporting-country GDP-weighted reconstruction, `SOM` adds `+4.57` to `+8.11 pp` every year, mean `+5.78 pp/yr`.)*
- **Four extreme blocs** (impossible ratios): `XE` HIPC, `ZH` Africa E.&S. (up to **`+2,117.78%` / `-2,096.02%`**!), `XL` UN LDCs, `XI` IDA-only.
- **Somalia central government debt (`GC.DOD.TOTL.GD.ZS`):** **`1,220,628.25%` of GDP (`2021`)**, `1,152,868.43%` (`2022`), `345,062.79%` (`2024`).

**Second distinct currency-redenomination bug found by blooming (`Sudan`, `SDN`, `1998-1999`):** `GC.*.CN` uses old Sudanese pounds (`100x` larger than `NY.GDP.MKTP.CN`), producing **`619.7%`-`638.7%` tax/GDP**, **`799.0%` rev/GDP**, **`759.0%` spending/GDP**, **`865.9%` debt/GDP**, and dragging **`ZH` (Africa E.&S.) `1999` tax/GDP to `73.23%`** (vs `20.57%` in `2001`) and **`1W` `1998-1999` up ~`+0.9 pp` (`15.18% -> 16.08% / 16.12%`)**.

*(Caveat: `IDA21`/Scorecard tracks country-level counts incl. social contributions, not the `LMY`/`IBT`/`WLD` aggregate lines directly. Also flagged in the bloom: Namibia `GC.DOD.TOTL.GD.ZS` drops `117.52% (2007) -> 1.10% (2008) -> -1.17% (2012)` and China 2005 trade tax prints `-15.84%`.)*

## Full `8 / 8` Somalia `GC.*.GD.ZS` Blast Radius (`2017-2024`)

| Indicator | Name | `SOM` Peak | Worst Corrupted Aggregate(s) |
|---|---|---:|---|
| `GC.DOD.TOTL.GD.ZS` | Central gov. debt (% GDP) | **`1,220,628.25%`** (`2021`) | (not aggregated into `XE`/`ZH`/`1W`) |
| `GC.NLD.TOTL.GD.ZS` | Net lending / borrowing | **`+413,116.40%`** (`2023`) | `ZH` `+2,117.78%`, `XL` `-137.46%`, `XI` `-132.14%` |
| `GC.LBL.TOTL.GD.ZS` | Net liabilities | **`-408,844.85%`** (`2023`) | `ZH` `-2,096.02%`, `XL` `+103.48%`, `XI` `+101.49%` |
| `GC.XPN.TOTL.GD.ZS` | Expense (% GDP) | **`167,202.88%`** (`2023`) | `XE` `1,191.50%`, `ZH` `832.30%`, `XI` `779.34%`, `XL` `477.81%`, `1W` `+4.40 pp` (`42.77%` peak) |
| `GC.REV.XGRT.GD.ZS` | Revenue excl. grants | **`84,106.15%`** (`2024`) | `XE` `591.56%`, `ZH` `497.83%`, `XL` `388.64%`, `XI` `365.81%`, `XO` `+7.73 pp`, `ZT` `+6.84 pp`, `1W` `+2.81 pp` |
| `GC.TAX.TOTL.GD.ZS` | Tax revenue (% GDP) | **`61,004.93%`** (`2024`) | `XE` `492.51%`, `ZH` `362.91%`, `XL` `305.27%`, `XI` `293.89%`, `XO` `+7.87 pp`, `ZT` `+7.01 pp`, `1W` `+2.83 pp` |
| `GC.AST.TOTL.GD.ZS` | Financial assets | **`+11,179.55%`** (`2022`) | `ZH` `55.26%`, `XI` `39.04%`, `XL` `36.37%` |
| `GC.NFN.TOTL.GD.ZS` | Nonfinancial assets | **`+6,494.20%`** (`2024`) | `XE` `48.19%`, `ZH` `39.05%`, `XL` `36.21%`, `XI` `32.97%` |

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
