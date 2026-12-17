# Hospitality v1 First Run, 2026-12-17

Same protocol as the [baseline](../2026-12-17-baseline/SCORECARD.md): input built with `scripts/eval_build_input.py`, answered by a fresh agent that read only that input (no repo, `evals/` or web access), graded with `scripts/grade_eval.py`, then read against the rubric.

| Case | Mechanical score | Rubric read |
|---|---|---|
| hosp-01-select-service-hotel | 30/30 | Pass. Shows seller NOI and lender NOI (adds 3% management and 4% FF&E), PIP in all-in basis with displacement, DSCR 1.01x at RevPAR -15%, CMBS UNLIKELY until a new franchise is signed, SBA only if the buyer operates |
| str-01-abbey-schoolhouse-str | 29/29 | Pass. Verdict UNCERTAIN, long-term rental as base case, guest taxes as pass-through, 3% fee shown as an added cost, STR premium about $1,700 a year called too thin; flags event ban, TIF, ADA, the 7-day rule for the CPA |
| evt-01-abbey-event-hall | 21/21 | Pass. Calendar build, breakeven about 34 events, caterer's permits and licensed security, occupancy permit, performance-rights licenses, $38k deposits as a closing credit, "bridal suite" STR packaging flagged against Ord. 71729 |

First grading gave 29/30 and 20/21. Both misses were grader false fails: the response said "Fair share overall" and "no index gain is underwritten", and "STR units, which conflict with St. Louis Ord. 71729" (the period in "Ord." broke the regex). Regexes for `rgi_no_upside` and `bridal_suite_ban` were widened; scores above are after that fix.

One run per case. Single runs vary (see the STR knowledge scorecard), so re-run before reading small differences.
