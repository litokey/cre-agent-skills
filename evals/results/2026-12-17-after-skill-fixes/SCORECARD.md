# Re-run After Skill Fixes, 2026-12-17

Same protocol as the [baseline](../2026-12-17-baseline/SCORECARD.md): fresh Claude Opus 5.5 session per case, input from `scripts/eval_build_input.py`, no repo, expected-answer or web access. One run per case.

## Skill changes tested

1. `financial-model-builder`, `scenario-analyst`: new Step 0 for non-multifamily deals (say which benchmarks do not apply, build each stream on its own driver, cite or mark unverified, not-advice line) plus matching quality checks.
2. `specialty-use-agreement-reviewer`: name the local STR ordinance with permits, event ban, TIF/abatement bar and court status, each with source and date, or write "STR ordinance not verified" as a Critical item. New Annual Economics per Space table.
3. `legal-title-review`: zoning step checks each use on mixed-use sites, including the STR ordinance items.
4. `industrial-underwriting-model-builder`: lost rent during downtime priced at market rent, convention stated.

## Results

| Case | Baseline | After | What changed |
|---|---|---|---|
| mu-01 Abbey underwrite | 30/35 FAIL | **34/35** | Property-type fit table, not-advice line, every regulatory fact marked unverified, STR ordinance a Critical item. Still fails `court_status`: with no web access it cannot know about the April 2025 injunction, so it lists "any pending court challenge" as a check instead. |
| mu-02 Abbey ghost kitchen | 14/16 PARTIAL | **16/16** | States $33,600/yr per kitchen and $26,400 net of utilities. |
| ind-01 Warehouse | 14/15 PARTIAL | **15/15** | Lost rent at $8.50 market; rollover cost within tolerance. |
| mf-01 Garden MF (regression) | 19/19 | **19/19** | No change; Step 0 is skipped for multifamily, as intended. |

Untouched cases (off-01, ret-01, dev-01, cm-01) keep their baseline passes; their skills did not change.

## Grader fix

`not_advice` in mu-01 missed "Not legal, tax or financial advice". Widened to allow other words between "not" and "advice".

## Remaining gap

The mu-01 STR facts (Ordinance 71729, event ban, TIF bar, injunction) only appear when the session can search the web or the knowledge base carries a dated note. The skill now forces the check and flags it Critical, which is the right fallback. Next step if wanted: a dated St. Louis STR note in `knowledge/property-type-closing-matrix.md`.
