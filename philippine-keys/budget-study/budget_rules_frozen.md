# Budget and ordinary life, 1946-2027: rules frozen before scoring
Frozen 23 December 2026. Seen so far: year coverage and table layouts; DBM's sector percentages for
2017-2026; the 2026 and 2027 totals; the wage series from the stress index. Not seen: the 1946-2024
spending series, life expectancy, child deaths or income values, or any link between them.

## Budget measures
- S = government spending as % of the economy, 1946-2024: IMF Public Finances in Modern History, via
  Our World in Data. It may mix central and general government; compared with DBM totals from 1987.
- Y = income per person: World Bank constant pesos 1960-2025; 1946-1959 backcast with Maddison growth.
- B = real government spending per Filipino = S x Y, shown in 2025 pesos.
- Pesos of the day: S x nominal GDP, 1960 on. No nominal GDP before that, so no peso line before that.
- Where it went: DBM sector shares, 1987-2026.
- 2025-2027 are programmed or proposed, drawn differently from actual spending.

## Ordinary-life measures
L life expectancy 1950-2023; M child deaths under 5, 1950-2024; Y income per person 1946-2025;
W real Metro Manila minimum wage 1960-2025. Poverty, hunger and schooling are too sparse to test: shown or
quoted only.

## Test 1: after a bigger budget year, does life improve faster?
- Budget change in year t = log change in B for L and M; change in S for Y and W (B contains Y, so using B
  there would be circular).
- Life change = average yearly improvement over t+1..t+3 minus that over t-3..t-1 (log change; for M a
  fall counts as improvement).
- Spearman correlation; p from circular shifts of the budget series, two-sided.
- Counts as a link only if |rho| >= 0.30 and p <= 0.0125 (0.05 split across four measures).
- L and M are smoothed by the UN, so a null result there is weak evidence of no effect.

## Test 2: TimesFM, expected against actual, by president
- Give TimesFM 2.5 only the data up to the year before each term, then project the term. Terms: Aquino C.
  1986-91, Ramos 1992-97, Estrada 1998-2000, Arroyo 2001-09, Aquino B. 2010-15, Duterte 2016-21, Marcos Jr
  2022 to last data. Earlier terms have too little history to learn from.
- Better or worse than expected = last year of term outside the p10-p90 range. Inside = as expected.
- Then compare with growth in B over the same term. Seven terms: described, no significance claimed.
- UN series have been revised with later knowledge, so the "past" the model sees is slightly informed.

## What this cannot show
That the budget caused anything. Growth, medicine, migration money, war, El Nino and COVID all move too.
