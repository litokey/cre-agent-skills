# mu-01 With Local STR Knowledge, 2026-12-17

Same protocol as the [baseline](../2026-12-17-baseline/SCORECARD.md). The case now loads `knowledge/local-str-regulation.md` alongside its skills (added to the "Skills under test" line), as a real session would through the skill's Related Knowledge Bases.

## Changes tested

- New `knowledge/local-str-regulation.md`: STR legality checklist for any city, plus a City of St. Louis example dated 2026-12-17 (Ord. 71729 injunction since April 2025, event ban, TIF and abatement bar, Ord. 72095 3% STR license fee from 2026-02-23). Sources in `research/leasing/local-str-regulation-research.md`.
- Underwriting skills: if the response adds a cost the inputs leave out, it shows results both as given and with the addition.
- mu-01 `owner_unit_rent_counted` check no longer fires on "Owner unit $0 + 1 unit x $1,400".

## Results

| Run | Score | Notes |
|---|---|---|
| Baseline | 30/35 | No ordinance facts, no fit note, no not-advice line |
| After skill fixes (PR 5) | 34/35 | Missed the injunction (no web access) |
| Run A: KB loaded, before the "as given" rule | 30/35 with the corrected check | Got every ordinance fact right and added the 3% fee on its own, but reported only the post-fee numbers, so cap rate and the events stress did not match. Also left out historic review and deed restrictions this time (run-to-run variance) |
| Run B: KB plus the "as given" rule | **35/35** | Shows numbers as given and with the fee (NOI $170,071 vs $167,090; DSCR 1.41x vs 1.39x). All ordinance facts cited with dates |

One run each, so Run A's missed title items are a reminder that single runs vary.
