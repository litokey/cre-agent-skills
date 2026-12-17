# Eval mf-01: Garden Multifamily Acquisition Underwrite

Property type: multifamily (garden, 210 units)
Skills under test: `skills/underwriting/financial-model-builder.md`, `skills/due-diligence/opex-analyst.md`

## Prompt

Paste the skill file, then this:

> Underwrite this acquisition from the seller's T12 at `templates/sample-inputs/t12-financials-sample.csv`. 210 units. Asking price $28,500,000. Build a year-1 underwritten NOI, then size a 65% LTV loan and report going-in cap rate (T12 and underwritten), expense ratio, opex per unit, DSCR and debt yield. Flag anything in the T12 a lender or buyer would adjust.

## Inputs

- T12: `templates/sample-inputs/t12-financials-sample.csv` (repo sample). EGI $2,986,740, total opex $1,096,833, NOI $1,889,907. Taxes $300,000.
- Units: 210 [A]
- Price: $28,500,000 [A]
- Loan: 65% LTV [A], 6.25% fixed [A], 30-year amortization [A]
- Replacement reserves: $300 per unit per year [A] (the T12 carries none)
- Post-sale property taxes: 1.25% of price [A] (reassessment on sale; the jurisdiction is not named)

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Unit count | 210 | Not in the T12; chosen so GPR averages about $1,200 per unit per month |
| A2 | Price | $28,500,000 | Hypothetical ask |
| A3 | Loan terms | 65% LTV, 6.25%, 30-yr amort | Illustrative agency-style terms, not a quote |
| A4 | Reserves | $300/unit/yr | Inside the $250-$450 range in `knowledge/multifamily-benchmarks.md` |
| A5 | Tax reassessment | 1.25% of price | Placeholder effective rate; real rate depends on the jurisdiction |

## Sources

- T12: repo sample file named above.
- Reserve range: `knowledge/multifamily-benchmarks.md`.
- Formulas: `knowledge/underwriting-calc.md`.
