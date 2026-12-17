# Eval off-01: Office Suite Renew vs Trade-Out

Property type: office (multi-tenant, full-service gross)
Skills under test: `skills/leasing/renew-vs-trade-out-analyst.md` (leasing pack), with `knowledge/leasing-economics.md`

## Prompt

Paste the skill file, then this:

> Landlord side. Should we renew the tenant in Suite 400 on their proposal or let them go and re-lease? Show NPV of each path at an 8% discount rate, discounted and undiscounted NER for the renewal, and the renewal starting rent at which we would be indifferent. Use monthly discounting, TI and LC paid at lease start.

## Inputs

- Suite 400: 10,000 RSF [A], full-service gross. In-place $30.00/RSF [A], expires in 90 days. No remaining options.
- Renewal proposal from tenant: 60 months starting month 1, $29.00/RSF [A] with 3% annual bumps [A], 3 months free gross rent [A], TI $15/RSF [A], renewal LC $4/RSF [A].
- Trade-out (market, per landlord's broker): 6 months downtime [A], then 60-month lease at $33.00/RSF [A], 3% bumps [A], 4 months free [A], TI $35/RSF [A], new-deal LC $8/RSF [A] paid at month 6.
- Carry while vacant: $12.00/RSF/yr of operating expense that a full-service gross landlord pays with no tenant [A]. Make-ready $1.50/RSF at month 0 [A].
- Discount rate: 8% [A].
- Tenant: regional engineering firm, 40 staff, no guaranty, paid on time for 7 years [A].

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Suite size and in-place rent | 10,000 RSF, $30.00 | Hypothetical suite |
| A2 | Renewal terms | $29.00, 3%, 3 mo free, TI $15, LC $4 | Hypothetical tenant proposal |
| A3 | Market terms | $33.00, 3%, 4 mo free, TI $35, LC $8 | Broker view, not comps; a real run needs dated comps |
| A4 | Downtime | 6 months | Placeholder; set from submarket absorption |
| A5 | Carry | $12.00/RSF/yr + $1.50 make-ready | Placeholder opex for a full-service building |
| A6 | Discount rate | 8% | Inside the 7-8% default in `knowledge/leasing-economics.md`; still an assumption |

## Sources

- Method: `knowledge/leasing-economics.md` (discounted NER, renewal vs trade-out formulas).
