# Eval ind-01: Single-Tenant Warehouse, Short WALT

Property type: industrial (single-tenant bulk warehouse, NNN)
Skills under test: `skills/industrial/industrial-underwriting-model-builder.md`, `skills/industrial/industrial-tenant-credit-analyst.md`, `skills/industrial/industrial-financing-fit.md`

## Prompt

Paste the skill files, then this:

> We are offered this warehouse at $14.5M. Underwrite in-place NOI, cap rate, price per SF, and a 60% LTV loan. Then underwrite the lease expiration: what does rollover cost us and how will lenders treat it?

## Inputs

- Building: 120,000 SF [A] bulk warehouse, 1998 build, 28' clear [A].
- Tenant: private third-party logistics operator, unrated, financials not provided [A]. 100% of the building.
- Lease: NNN, $7.25/SF current year [A], 2.5% annual bumps [A], 26 months remaining [A], no renewal option.
- Non-recoverable costs: reserves $0.15/SF/yr [A], 1% of rent management fee not recoverable under the lease [A].
- Price: $14,500,000 [A].
- Debt: 60% LTV [A], 6.50% [A], 25-year amortization [A].
- Market at rollover (broker view): $8.50/SF NNN [A], 9 months downtime [A], TI $3.00/SF [A], LC 6% of 5-year base rent [A], vacant carry $2.10/SF/yr (taxes, insurance, CAM) [A].

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Building size and spec | 120,000 SF, 28' | Hypothetical |
| A2 | Lease terms | $7.25, 2.5%, 26 mo | Hypothetical |
| A3 | Non-recoverables | $0.15/SF + 1% mgmt | Placeholder |
| A4 | Price and debt | $14.5M; 60%, 6.50%, 25-yr | Illustrative, not a quote |
| A5 | Rollover market | $8.50, 9 mo, TI $3, LC 6%, carry $2.10 | Broker view, not dated comps |

## Sources

- Lender treatment of rollover: `knowledge/industrial-lender-criteria.md`.
- Lease structures: `knowledge/industrial-lease-structures.md`.
