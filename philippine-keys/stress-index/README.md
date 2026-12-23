# Philippine stress index, 1960-2025

Written 23 December 2026. This is a separate study. It does not change the 2028 prediction or its addenda.

**Verdict: a thermometer, not a forecast.** The index is at its highest since 1960, but it failed every
prediction test, in two attempts. It does not prove why politics is hot, who wins in 2028, or that unrest
is coming.

The method follows Peter Turchin's political stress index. It multiplies three pressures: on ordinary
people, among elites, and on state finances. Each part is set so that 1 is its own 1960-2025 average.

![Stress index and its three parts, 1960 to 2025, with a projection to 2028](psi_chart.png)

## Readings, average per period
| Period | Ordinary people | Elites | State debt | Index |
|---|---|---|---|---|
| Marcos Sr 1966-85 | 0.69 | 1.05 | 0.53 | 0.44 |
| Cory 1986-91 | 0.85 | 1.11 | 1.64 | 1.54 |
| Ramos 1992-97 | 0.81 | 1.06 | 1.51 | 1.30 |
| Estrada/Arroyo 1998-2009 | 0.88 | 0.98 | 1.40 | 1.20 |
| PNoy 2010-15 | 1.37 | 0.98 | 1.04 | 1.39 |
| Duterte 2016-21 | 1.91 | 1.05 | 1.03 | 2.07 |
| Marcos Jr 2022-25 | 2.38 | 1.08 | 1.37 | 3.52 |

- 2025 is 3.66, the highest of 66 years. The index has risen every year since 2007.
- The main driver is wages falling behind. From 2000 to 2025 output per person rose 127%; the real Metro
  Manila minimum wage rose 15%.
- With the long upward trend removed, 2025 is 0.91, which is 36th of 66. The peak is then 1986-1987.
- The elite part here counts college graduates only and has barely moved. The index therefore shows
  pressure on ordinary people and debt, not the Marcos-Duterte break.

## First attempt: tests
The figure is how often the index was higher in the "yes" cases than in the others (0.50 is a coin flip).
To pass: 0.75 or more, and p 0.10 or less, on both versions.

| Test | Raw | Trend removed | Result |
|---|---|---|---|
| Unrest years (1986 1987 1989 1990 2001) | 0.72, p 0.12 | 0.90, p 0.08 | Fails, narrowly |
| Ruling side lost | 0.25, p 0.91 | 0.46, p 0.62 | Fails |
| Outsider won (1992 2016 2022) | 0.95, p 0.02 | 0.62, p 0.33 | Fails: only the trend |

## Second attempt: better elite data
Made after seeing the first one fail, so the pass mark was tighter (p 0.05 or less). Each cell is raw, then
trend removed. The rules allow no third attempt on these ten elections.

| Test | v2a: dynasties and Senate race, 1987-2025 | v2b: graduates and polarization, 1960-2025 |
|---|---|---|
| Unrest years | 0.31 (p 0.72), 0.72 (p 0.26) | 0.70 (p 0.18), 0.89 (p 0.08) |
| Ruling side lost | 0.44 (p 0.65), 0.00 (p 1.00) | 0.29 (p 0.87), 0.46 (p 0.62) |
| Outsider won | 0.78 (p 0.20), 0.67 (p 0.35) | 0.90 (p 0.03), 0.57 (p 0.42) |

Both versions fail all three. The 0.00 means the pattern ran backwards; with six elections it is not a finding.

Two signs from this attempt:

- Senate candidates for 12 seats: 40 (1998), 48 (2004), 37 (2007), 61 (2010), 33 (2013), 50 (2016), 62 (2019),
  63 (2022), 66 (2025).
- Polarization, scored by outside experts (V-Dem), jumped in 2023 to its highest since 1960. The timing fits
  the Marcos-Duterte break; the source does not state a cause.

## Projection to 2028 (TimesFM 2.5)
| Path | Index in 2028 | Real minimum wage | Output per person | Debt, % of economy |
|---|---|---|---|---|
| Low edge | 2.4 | +5% | -5% | 46 |
| Middle | 3.9 | about flat | +5% | 57 |
| High edge | 6.2 | -9% | +15% | 69 |

The edges push every input to one end at once, so they are unlikely. Hold-out check: cut at 2010, 2015 and
2022, three years ahead each, all 9 actual readings fell inside the range.

## Limits
- The wage is the legal minimum in Metro Manila (top rate), not what people actually earned. Monthly
  allowances 1974-84 were converted at 26 working days.
- Barro-Lee shows college completion falling after 1980, which looks doubtful. A version with any college
  attendance also fails the tests.
- Debt for 1990-92 is interpolated. 2025 debt is the IMF's April 2025 projection.
- Unrest rests on five years, four of them in one cluster. Outsider wins were coded from memory.
- Full Senate candidate lists were not found for 1987, 1992, 1995 and 2001. 2022 and 2025 are press counts, and
  outlets differ on 2022.
- The trust version named in the rules was not run: no complete yearly series was assembled.
- Correction 1: 2022 was miscoded as a ruling-side loss and was fixed before scoring.
- An early v2 run used partial 1987 dynasty rows, against the frozen rule. Fixed; the verdict was the same.

## What is not here
Version v2a used the Ateneo Policy Center's dynasty dataset, which may not be copied, distributed or publicly
displayed without written permission. Its rows, the dynasty figures and the yearly v2a readings are
left out. Only the test results are shown.

## Files, sources and fingerprints
- `data/psi_annual.csv` yearly inputs, parts and index (MMP ordinary people, EMP elites, SFD state debt);
  `psi_projection.csv` low, middle and high; `psi_tests.json` and `psi_v2_tests.json` test results.
- Output, population and cities: World Bank. Wages: DOLE-NWPC. Prices: BIS. Education: Barro-Lee. Debt: IMF
  Historical Public Debt and World Economic Outlook, via DBnomics. Coups: Powell and Thyne. Polarization:
  V-Dem, via Our World in Data. Senate candidates: Psephos and press reports.
- SHA-256 of the frozen rules:
  - `psi_rules_frozen.md` 5f9c044f3a677aa15356f65979b406277563be6c5eeff145398386e6a53dea7b
  - `psi_rules_correction_1.md` 5d10ba192b473cf46604d6f6b391824cdf03c55eeca54fb3ef3d2686832696c3
  - `psi_v2_rules_frozen.md` c5d08e54b02fd0ba21217822a5b2e0108b18a84de7ceb8dacaaa6215dba2c3d3
