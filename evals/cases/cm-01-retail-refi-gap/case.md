# Eval cm-01: Retail Strip Refinance Proceeds Gap

Property type: retail (unanchored strip), capital markets
Skills under test: `skills/capital-markets/refinance-proceeds-gap-analyzer.md`

## Prompt

Paste the skill file, then this:

> Our loan matures in 5 months. How big is the hole? Size the new loan on LTV, DSCR and debt yield, tell me which constraint binds, and give total uses and the equity gap.

## Inputs

- Payoff: $12,000,000 [A]; exit fee 0.5% of payoff [A].
- NOI: $1,050,000 in place and stabilized [A].
- Value: 7.5% cap rate [A] (no appraisal yet).
- New loan market terms: max 65% LTV [A], min 1.30x DSCR [A], min 10.0% debt yield [A], 6.75% rate [A], 25-year amortization [A].
- Closing costs: 1.5% of new loan [A]. Lender-required reserves at closing: $250,000 [A].
- Sponsor: has $1.5M liquid [A].

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Payoff and exit fee | $12.0M, 0.5% | Hypothetical loan |
| A2 | NOI | $1,050,000 | Hypothetical; a real run needs T12 and rent roll |
| A3 | Cap rate | 7.5% | No appraisal; placeholder |
| A4 | Lender box | 65% / 1.30x / 10% / 6.75% / 25-yr | Illustrative, not a quote |
| A5 | Closing and reserves | 1.5%, $250k | Placeholder |
| A6 | Sponsor liquidity | $1.5M | Hypothetical |

## Sources

- Sizing formulas: `knowledge/underwriting-calc.md`; rescue options: `knowledge/rescue-capital-and-pref-equity.md`.
