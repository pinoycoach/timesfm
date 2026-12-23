# Philippine stress index (Psi): rules frozen before scoring

Frozen 23 December 2026. At this point only year coverage had been checked, not values
(exceptions already known from earlier work: inflation, SWS/Pulse ratings, our own v3 key cells).
Purpose: a stress gauge beside the keys. It does NOT change the 2028 prediction or its addenda.

## Formula (after Turchin): Psi = MMP x EMP x SFD, annual, 1960-2025
Each factor is divided by its own 1960-2025 mean, so 1.0 = average. No weights, no tuning.

MMP (pressure on ordinary people) = (1/w) x urban share x share of population aged 20-29
- w = relative wage = real daily minimum wage / real GDP per person.
- Wage: DOLE-NWPC. Metro Manila non-agriculture, basic wage plus mandated allowances (COLA),
  time-weighted average over each year. Deflated by BIS consumer prices.
- Urban share, ages 20-29, GDP per person: World Bank.

EMP (elite competition) = sqrt(a x b)
- a = share of population 15-64 with completed college (Barro-Lee, five-yearly, interpolated;
  after 2015 extended at its 2005-2015 growth rate).
- b = Senate candidates per seat contested (regular national elections, interpolated; the
  1972-1986 gap is bridged by straight line and flagged).
- If b cannot be sourced for at least 80% of elections, EMP = a alone, and that is stated.

SFD (state fiscal distress) = public debt / GDP
- IMF Historical Public Debt to 1992, IMF WEO from 1993. If they differ by more than 10% in the
  overlap, the older series is rescaled to WEO at 1993.
- Trust is left out of the core because no poll exists before 1986. Side version from 1986 only:
  SFD x (1 - share satisfied/trusting).

## Tests
Reading for an election = Psi in the calendar year BEFORE it, so it could have been known in time.
Elections: 1961 1965 1969 1986 1992 1998 2004 2010 2016 2022 (10; earlier ones lack inputs).
- T1 unrest: Psi in years with a coup attempt or an uprising that ousted a president, against
  other years. Source: a published coup dataset if reachable, else our own V11 cells, flagged.
- T2 ruling side lost: 1961 1965 1986 1998 2010 2016 2022 lost by our Rule A/B; 1969 1992 2004 won.
- T3 outsider win: winner's party was not one of the two largest camps in the outgoing House:
  1992 2016 2022 (coded from memory, flagged).
- Each test is run on raw Psi AND on Psi with its straight-line trend (in logs) removed, because a
  steadily rising index would "predict" anything that is more common in recent decades.
- Measure: chance that a random "yes" case scores above a random "no" case (AUC); exact
  permutation p for T2/T3. T1 uses circular shifts, because neighbouring years are not independent.

## Pass mark
A test passes only if AUC >= 0.75 AND p <= 0.10 on BOTH raw and detrended Psi.
Anything less: Psi is reported as description only, with no predictive claim.

## 2028
TimesFM 2.5 projects each input separately to 2027 (the reading year for 2028) and 2028.
Range = all inputs at their low ends together to all at their high ends together (deliberately wide).
