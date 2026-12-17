# Eval ret-01: Inline Retail, Two Competing Proposals

Property type: retail (grocery-anchored strip, inline space)
Skills under test: `skills/leasing/net-effective-rent-comparator.md` (leasing pack), `skills/retail/retail-co-tenancy-and-anchor-risk-analyst.md`

## Prompt

Paste the skill files, then this:

> Landlord side, NNN. Two prospects want Suite 12. Rank them on undiscounted NER, discounted NER at 8%, and NPV. Proposal B has a co-tenancy clause; stress it for the anchor going dark at month 25 for 12 months.

## Inputs

- Suite 12: 4,000 SF [A] inline, NNN (tenant pays CAM, taxes, insurance).
- Proposal A (local fitness studio): 120 months, $28.00/SF yrs 1-5 and $31.00/SF yrs 6-10 [A], 4 months free net rent [A], TI $40/SF [A], LC $9/SF total [A].
- Proposal B (regional fast-casual chain): 84 months, $30.00/SF with 2.5% annual bumps [A], 2 months free [A], TI $20/SF [A], LC $6/SF [A]. Co-tenancy: if the grocery anchor goes dark, rent drops to 50% until a replacement grocer opens, and the tenant may terminate after 12 months of reduced rent [A].
- Discount rate: 8% [A]. TI and LC paid at month 0.
- Stress for B: anchor dark from month 25 through month 36 (12 months at 50% rent), then replaced [A].

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Suite size | 4,000 SF | Hypothetical |
| A2 | Proposal A terms | as listed | Hypothetical |
| A3 | Proposal B terms incl. co-tenancy | as listed | Hypothetical |
| A4 | Discount rate | 8% | Default range in `knowledge/leasing-economics.md` |
| A5 | Anchor-dark stress | months 25-36 at 50% | Illustrative stress, not a forecast |

## Sources

- NER method: `knowledge/leasing-economics.md`.
- Co-tenancy mechanics: `knowledge/retail-lease-structures.md`.
