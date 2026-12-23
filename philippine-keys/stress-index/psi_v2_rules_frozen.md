# Stress index v2, elite factor only: rules frozen before scoring
Frozen 23 December 2026, AFTER v1 failed its tests. This is a second attempt and must be reported as one.
Seen so far: v1 results; coverage and layout of the new sources; three provinces' dynasty shares.
Not seen: any national dynasty share, candidate count, polarization value or v2 score.
MMP, SFD, tests, election coding (with Correction 1) and detrending are unchanged from v1.

## v2a, direct elite measure, 1987-2025
EMP = sqrt(dynasty share x Senate candidates per seat), each divided by its 1987-2025 mean
- Dynasty share: % of elected officials flagged "fat dynasty" (Ateneo Policy Center, 2022 update), all
  provinces pooled, per election; interpolated; 1992 carried back to 1987; 2022 carried forward to 2025.
- Candidates per seat: official candidates listed (Psephos; press reports for 2022 and 2025), 24 seats in 1987 and 1992, 12 or 13 after.
  Only pages that list losing candidates count. Missing elections are interpolated and named.
  If fewer than 7 of the 13 elections have counts, EMP = dynasty share alone.
- Direction assumed: more family concentration and more rivals per seat = more elite pressure.
- Elections readable: 1992 1998 2004 2010 2016 2022 (six). Smallest possible p for T2/T3 is 0.05.

## v2b, elite conflict, 1960-2025
EMP = sqrt(college share [v1] x political polarization [V-Dem, coded by outside experts; via Our World in Data])
- Polarization is rescaled to run 0-1 from its own scale limits, plus 0.1, so no year is zero.
- Warning set in advance: polarization sits close to unrest itself, so a T1 pass here is weak evidence.

## Pass mark (tighter, because this is a second attempt with two versions)
AUC 0.75 or more AND p 0.05 or less on BOTH raw and detrended. Otherwise: description only.
No third attempt will be scored on these ten elections.
Data terms: the Ateneo file may not be redistributed. Raw rows stay out of the repo and of any post.
