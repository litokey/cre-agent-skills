# Eval dev-01: Ground-Up Multifamily, Yield on Cost

Property type: development (ground-up multifamily)
Skills under test: `skills/development/development-budget-and-yield-on-cost-analyst.md`

## Prompt

Paste the skill file, then this:

> Go or no-go for IC. 120-unit garden deal. Compute total cost, cost per unit, stabilized NOI, untrended yield on cost, development spread against a 5.25% market cap rate, and profit on cost at that cap. What NOI would we need for a 150 bps spread?

## Inputs

- Units: 120 [A]
- Land $3,000,000 [A]; hard cost $24,000,000 [A]; soft $4,800,000 [A]; financing and interest reserve $2,400,000 [A]; developer fee $1,000,000 [A]; hard-cost contingency 5% [A].
- Stabilized rent $1,850/unit/month [A], vacancy 5% [A], other income $75/unit/month [A].
- Opex $6,500/unit/yr [A] plus reserves $300/unit/yr [A].
- Market cap rate 5.25% [A] (near the multifamily going-in figure cited in `knowledge/development-benchmarks.md`; a real run needs submarket comps).

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Budget lines | as listed | Hypothetical budget at concept stage |
| A2 | Contingency | 5% of hard | Thin for concept stage; the skill should say so |
| A3 | Rent, vacancy, other income | $1,850, 5%, $75 | Untrended, not from a market study |
| A4 | Opex + reserves | $6,800/unit | Placeholder |
| A5 | Market cap | 5.25% | National-level figure; KB warns against using it |

## Sources

- Spread method and dated cap rate references: `knowledge/development-benchmarks.md` (CBRE H1 2026 Cap Rate Survey via trade summary; practitioner spread targets).
