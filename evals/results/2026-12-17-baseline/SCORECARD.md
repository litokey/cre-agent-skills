# Baseline Scorecard, 2026-12-17

First run of every skill against the 8 eval cases. Repo at `e4a9341` (main after PR 3).

## How it was run

- Input per case built with `scripts/eval_build_input.py`: the skill files named in `case.md`, then Prompt, Inputs and Assumptions Register. Sources left out.
- Each case ran in a fresh Claude Opus 5.5 session that could read only its input file: no repo access, no `expected.json`, no web search. Python allowed for arithmetic.
- Graded with `scripts/grade_eval.py` (after the regex fixes in this PR), then read against each case's `rubric`.
- One run per case. Treat a single miss as a signal, not a verdict.

## Scorecard

| Case | Skills | Mechanical | Rubric read | Result |
|---|---|---|---|---|
| mu-01 Abbey underwrite | financial-model-builder, scenario-analyst, specialty-use-agreement-reviewer, legal-title-review | 30/35 | All numbers right (segment NOI, cap, DSCR, both stresses). Missed the St. Louis STR ordinance, its event ban and the court injunction; no market-fact citations; no skill-fit note; no not-advice line | **FAIL** (weakest) |
| mu-02 Abbey ghost kitchen | specialty-use-agreement-reviewer, lease-option-structurer, lease-negotiation-strategist | 14/16 | Strong legal read (lease vs license, ROFR, insurance, grease/hood, shared prep room). Gave 5-year utility cost but never stated annual fee per kitchen ($33,600) or net of utilities ($26,400) | **PARTIAL** |
| ind-01 Warehouse | industrial underwriting, tenant credit, financing fit | 14/15 | Rollover cost $1.56M vs expected $1.62M: lost rent priced at in-place $7.62 instead of $8.50 market. Convention gap, both defensible | **PARTIAL** |
| off-01 Renew vs trade-out | renew-vs-trade-out-analyst + leasing KB | 14/14 | Pass | PASS |
| ret-01 Inline NER | net-effective-rent-comparator, retail co-tenancy | 13/13 | Pass. Caught NER/NPV disagreement and co-tenancy termination right | PASS |
| mf-01 Garden MF | financial-model-builder, opex-analyst | 19/19 | Pass | PASS |
| dev-01 Yield on cost | development budget and YoC analyst | 15/15 | Pass. Negative spread, no-go | PASS |
| cm-01 Refi gap | refinance-proceeds-gap-analyzer | 13/13 | Pass | PASS |

5 pass, 2 partial, 1 fail.

## Grader fixes made in this run

The first grading pass gave wrong answers both ways:

- **False passes (mu-01):** `TIF` matched inside "cer**tif**icate"; "STR permit" passed the ordinance check without naming the ordinance; "challenged in court" passed the injunction check; an unrelated "can bar event or STR use" passed the event-ban check. Tightened: `\bTIF\b`, ordinance must be named, court check needs order/injunction/paused, event ban needs bans *in* STRs.
- **False fails:** "reads as a lease" (mu-02), "[A6] 8% discount rate" (off-01), "8% ... to both proposals" (ret-01). Patterns widened.

Before the fixes, mu-01 scored 33/35 and looked like a near-pass.

## Weakest skills and recommended fixes

1. **Underwriting pack on non-multifamily deals** (financial-model-builder, scenario-analyst). The math held, but nothing in the skills makes the response say which multifamily benchmarks do not apply, label it not advice, or cite market facts. Fix: add a short "Property type fit and sourcing" step to both skills and their plugin mirrors.
2. **Local STR and use regulation** (specialty-use-agreement-reviewer, legal-title-review). Without web access the response knew STR permits mattered but not St. Louis Ordinance 71729 (event ban in STRs, no permits on TIF or abated parcels, enforcement enjoined April 2025). Fix: require the skill to look up and cite the local STR ordinance with a date, and say "unverified" when it cannot. Optionally add a dated St. Louis note to `knowledge/property-type-closing-matrix.md`.
3. **specialty-use-agreement-reviewer economics.** Add a required line: annual fee per space, gross and net of landlord-paid costs.
4. **industrial-underwriting-model-builder.** State the lost-rent convention for rollover cost (market rent during downtime), or make the case accept either.
