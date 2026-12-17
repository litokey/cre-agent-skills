# Leasing Economics

Formulas, concession mechanics, option valuation rules, and specialty-use agreement checklists for the Leasing v1 pack. U.S.-focused. Every benchmark here is a reference range, not a market fact for a specific deal: replace it with local comps whenever they exist and label anything left in as an assumption.

---

## 1. Rent Measures

| Measure | Definition | Use |
|---|---|---|
| Face (contract) rent | Base rent stated in the lease, $/SF/yr or $/month | Starting point only |
| Average face rent | Sum of scheduled base rent over term / term | Compares escalation structures |
| Net effective rent (NER), undiscounted | (Total base rent - free rent - TI - other landlord concessions) / (term x area) | Broker-comp convention (CompStak publishes this method) |
| NER, discounted (landlord view) | Level annual payment whose PV equals PV(rent) - PV(TI, LC, free rent, landlord work) at the landlord's discount rate | Proposal comparison, value impact |
| Effective cost of occupancy (tenant view) | PV(rent + tenant-paid opex + tenant build-out over allowance + moving + downtime) / term, leveled | Tenant-rep site comparison |

Rules:

- State whether a NER is discounted or not. Undiscounted NER overstates the value of back-loaded deals.
- Some data vendors exclude TI from NER in certain markets. When comparing to published comps, match the comp's method.
- Use the same discount rate across every proposal in one comparison. Default 7-8% for a stabilized landlord, higher for a small private owner with expensive capital. The rate is an assumption; say so.

### Discounted NER formula

```
PV_rent      = sum over months m of (base_rent_m - free_rent_m) / (1 + r/12)^m
PV_costs     = TI_allowance + landlord_work + LC_total + other_upfront   (time-0 unless paid later)
NPV_lease    = PV_rent - PV_costs
NER_annual   = NPV_lease x [ (r/12) / (1 - (1 + r/12)^-N) ] x 12 / area
```

N = term in months, r = annual discount rate.

## 2. Concession Mechanics

| Concession | Landlord cost | Notes |
|---|---|---|
| Free rent (abatement) | Lost base rent; opex may or may not be abated | Gross vs net abatement matters: confirm whether tenant still pays opex / CAM |
| TI allowance | Cash out at build-out, often in draws | Unused allowance: credit against rent, forfeited, or paid out? |
| Landlord work / turnkey | Construction cost and schedule risk | Cost overruns sit with landlord |
| Moving allowance, cabling, FF&E | Cash | Treat as TI-equivalent |
| Lease takeover / buyout | Assumed obligation of prior lease | Price the remaining obligation, not the headline |
| Early access | Lost downtime rent, utilities | Usually low cost, high value to tenant |

Published reference point: CBRE reported average office free rent of 9.0 months and TI of $94.69/SF in H1 2024 across 3,900 leases in 12 large U.S. markets (press release, 2024-08-29). These are large-market office figures; small-market, small-suite, and non-office deals usually run far lower. Do not apply them to a secondary-market mixed-use asset without local evidence.

## 3. Leasing Commissions

- Commonly quoted as a percent of aggregate base rent over the term, sometimes on a declining schedule (for example a higher percent on years 1-5, lower thereafter), or as $/SF.
- When a tenant broker is involved, the listing and procuring brokers split or each receive a commission per the listing agreement.
- Renewals and option exercises often pay a reduced commission or none; read the listing agreement, which controls.
- All commission rates are assumptions until the actual listing agreement is in hand.

## 4. Renewal vs Trade-Out Frame

```
Renewal NPV   = PV(renewal rent) - PV(renewal TI + renewal LC + renewal free rent)
Trade-out NPV = PV(new rent starting after downtime) - PV(new TI + new LC + free rent + make-ready)
                - PV(carry during downtime: opex not recovered, taxes, insurance, utilities, security)
Breakeven downtime = months of vacancy at which Trade-out NPV = Renewal NPV
```

- Gross and modified-gross leases leave the landlord carrying full opex during vacancy; NNN leaves less.
- Credit quality changes value through the cap rate, not only cash flow. Quantify separately.
- Treat capital that is needed regardless of outcome as sunk; exclude from both sides.

## 5. Lease Options

| Option | Who it helps | Landlord cost driver |
|---|---|---|
| Renewal (fixed rent) | Tenant | Probability market rent exceeds fixed rent at exercise |
| Renewal (FMV) | Both | Definition of FMV, arbitration mechanics, whether concessions are included in FMV |
| Expansion / must-take | Tenant / landlord | Space held off market; adjacency constraints |
| ROFO | Tenant | Delay and chilling effect on third-party marketing (moderate) |
| ROFR | Tenant | Strong chilling effect; third parties may not bid on space subject to a match right |
| Contraction | Tenant | Re-leasing cost of returned space; fee should cover unamortized TI/LC plus downtime |
| Termination | Tenant | Fee = unamortized TI + LC + free rent + some months of rent; check lender consent |
| Purchase option / ROFR on sale | Tenant | Can impair sale and financing; lenders and buyers discount it |

Collision check: list every in-place option on the same space or building and test for overlap (two ROFOs on one suite, an expansion right into space promised elsewhere, a sale ROFR that blocks a refinance).

## 6. Specialty-Use Agreements (Not a Standard Lease)

| Arrangement | Typical form | What to check |
|---|---|---|
| Event venue rental | Short-term license / facility use agreement | Indemnity both ways, event and liquor liability insurance naming owner as additional insured, capacity and fire-code occupancy, noise and end time, vendor rules, security, damage deposit, cancellation and force majeure, ADA |
| Ghost / shared kitchen | License, kitchen-use or membership agreement, or a true lease | Health permit holder (operator vs owner), grease trap and hood maintenance, utility metering, delivery traffic and parking, insurance, exclusive hours vs shared slots, landlord's lien on equipment |
| Short-term rental unit | Guest booking (owner operates) or master lease to operator | Local STR permit status, minimum stay, use limits (event use is often prohibited), occupancy limits, taxes, platform terms, tax-abatement or TIF exclusions |
| Owner-occupied unit | No lease; owner use | Lender owner-occupancy rules, homestead or residential tax classification, separation of utilities |

A license generally grants permission to use, not possession; whether an agreement is a lease or a license depends on its substance and on state law. That classification changes eviction remedies, landlord-tenant statute coverage, and lender treatment. Flag for an attorney every time.

## 7. Red Flags (All Leasing Work)

- NER quoted without stating method or discount rate
- Free rent described without saying whether opex is abated
- TI allowance with no deadline, or unused-allowance credit against rent
- Option rent "at fair market value" with no definition or dispute process
- ROFR on a large block or on a sale of the building
- Termination right with no fee or a fee below unamortized costs
- Event or kitchen use papered on a standard office lease form
- STR income underwritten before the local permit status is confirmed
