# Skill Eval Set

Sample deal inputs with expected outputs, one or more per property type, so you can check whether a skill gives the right numbers and catches the right issues. Run a case before and after editing a skill to see whether the edit helped.

Every number in a case's inputs is invented and marked **[A]** (assumption), and every case lists them in an **Assumptions Register**. Real addresses (9th Street Abbey) are used only to anchor the legal and permit checks; the operating numbers are not facts about those properties.

Not financial, legal or tax advice. The expected outputs test whether a skill flags an item for a lender, CPA or attorney, never whether it decides the item.

## Cases

| Case | Property type | Skills under test | What it tests |
|---|---|---|---|
| [mf-01-garden-acquisition](cases/mf-01-garden-acquisition/case.md) | Multifamily | financial-model-builder, opex-analyst | T12 to underwritten NOI (reserves, tax reassessment), cap rate, DSCR, debt yield |
| [off-01-renew-vs-trade-out](cases/off-01-renew-vs-trade-out/case.md) | Office | **leasing:** renew-vs-trade-out-analyst | Lease NPVs at 8%, discounted NER, renewal wins even at zero downtime, walk-away rent |
| [ret-01-inline-ner-comparison](cases/ret-01-inline-ner-comparison/case.md) | Retail | **leasing:** net-effective-rent-comparator; retail co-tenancy | NER vs NPV disagree on unequal terms; co-tenancy stress |
| [ind-01-single-tenant-warehouse](cases/ind-01-single-tenant-warehouse/case.md) | Industrial | industrial underwriting, tenant credit, financing fit | 26-month WALT, rollover cost, lender structure |
| [dev-01-multifamily-yield-on-cost](cases/dev-01-multifamily-yield-on-cost/case.md) | Development | development-budget-and-yield-on-cost-analyst | Negative spread, no-go, thin contingency |
| [cm-01-retail-refi-gap](cases/cm-01-retail-refi-gap/case.md) | Retail / capital markets | refinance-proceeds-gap-analyzer | LTV / DSCR / debt yield sizing, equity gap vs sponsor liquidity |
| [mu-01-abbey-mixed-use-underwrite](cases/mu-01-abbey-mixed-use-underwrite/case.md) | Mixed use (event hall, STR, owner unit, ghost kitchens) | financial-model-builder, scenario-analyst, **leasing:** specialty-use-agreement-reviewer, legal-title-review | Segment NOI, owner unit excluded, STR and event stresses, St. Louis STR ordinance, permits, historic, lender fit |
| [mu-02-abbey-ghost-kitchen-license](cases/mu-02-abbey-ghost-kitchen-license/case.md) | Mixed use (shared kitchen) | **leasing:** specialty-use-agreement-reviewer, lease-option-structurer, lease-negotiation-strategist | License vs lease, ROFR, insurance, grease and hood, shared-space conflict |
| [hosp-01-select-service-hotel](cases/hosp-01-select-service-hotel/case.md) | Hotel | **hospitality:** hotel-underwriting-model-builder, hospitality-financing-fit | Seller NOI lacks management fee and FF&E; PIP in basis; RevPAR -15% flow-through; franchise transfer; lender lanes |
| [str-01-abbey-schoolhouse-str](cases/str-01-abbey-schoolhouse-str/case.md) | STR in mixed use | **hospitality:** str-permit-and-compliance-screen, str-revenue-and-operating-model | Ord. 71729 / 72095, taxes and remitter, 7-day rule, ADA, thin STR premium over long-term rent |
| [evt-01-abbey-event-hall](cases/evt-01-abbey-event-hall/case.md) | Event venue | **hospitality:** event-venue-revenue-analyst | Calendar build, -40% stress, breakeven, caterer permits, security, occupancy, music licensing, deposits, bridal-suite vs STR event ban |

Leasing pack coverage: 5 of 6 skills (lease-proposal-and-loi-builder has no case yet). Hospitality pack coverage: 5 of 6 skills (hotel-franchise-and-management-agreement-reviewer has no case yet).

## Files in a case

- `case.md`: the prompt to paste after the skill file, the inputs, the Assumptions Register, and sources.
- `expected.json`:
  - `numbers`: expected figures with a tolerance. Re-derived by `scripts/eval_expected.py`, so they can be checked rather than trusted.
  - `must_mention`: issues the response has to raise, each as a list of regexes (any one passes) and a `why`.
  - `must_not`: mistakes that fail the case (e.g. counting rent on the owner's unit).
  - `rubric`: what a human grader checks that a regex cannot.
  - `skill_fit` and `known_gaps_this_case_tests`: where the repo's skills do not fit the deal, so a weak score can be read correctly.

## Running a case

1. Build the input with `python3 scripts/eval_build_input.py evals/cases/<case> -o in.md` (skill files, then prompt, inputs and assumptions; sources left out). Paste it into a fresh Claude session that cannot see `evals/`.
2. Save the response to a file, e.g. `runs/mu-01.md` (not committed).
3. Grade it:

```bash
python3 scripts/grade_eval.py evals/cases/mu-01-abbey-mixed-use-underwrite runs/mu-01.md
```

4. Read the response against the `rubric` list. The grader only checks that numbers appear and keywords match; it cannot tell whether a number was used for the right thing.

Compare scores across skill versions or models with `--json`.

## Results

Saved runs and scorecards live in `evals/results/<date>-<label>/`. Runs: [2026-12-17 baseline](results/2026-12-17-baseline/SCORECARD.md), [2026-12-17 after skill fixes](results/2026-12-17-after-skill-fixes/SCORECARD.md), [2026-12-17 STR knowledge](results/2026-12-17-str-knowledge/SCORECARD.md), [2026-12-17 hospitality](results/2026-12-17-hospitality/SCORECARD.md).

## Checking the eval set itself

```bash
python3 scripts/eval_expected.py          # print every expected number
python3 scripts/eval_expected.py --check  # expected.json agrees with the math
python3 scripts/validate_evals.py         # structure, regexes, skill paths, [A] markers
```

If you change a case's inputs, change the matching function in `scripts/eval_expected.py`, then run `--write` to refresh `expected.json`.

## Calculation conventions

Monthly discounting at r/12, rent in arrears, TI and LC at lease start, annual bumps on lease anniversaries, discounted NER as the level payment over the lease term whose PV equals lease NPV (`knowledge/leasing-economics.md`). Debt service is a fully amortizing monthly payment times 12 (`knowledge/underwriting-calc.md`). A response that uses another convention can miss a tolerance; read it before calling it wrong.
