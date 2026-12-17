# Financial Model: 9th Street Abbey (1804-1808 S 9th St, St. Louis, MO 63104)
## Generated: 2026-12-17
## Status: MARGINAL. The base case passes, but the STR income can't be counted yet, and a 40% event decline takes DSCR below 1.0x.

**Bottom line.** On the inputs as given, Year 1 NOI is **$170,071**, a **9.19% cap rate** on $1.85M, and **1.41x DSCR** on the 75% LTV loan. If you add the St. Louis 3% STR license fee, which the inputs leave out, those become $167,090, 9.03% and 1.39x. The deal depends on two transactional income streams: events and STR.

- **Stress 1 (no STR permits):** DSCR falls to **1.26x**, just above a 1.25x covenant. The STR permit program is paused right now (see below), so I recommend treating this case as the alternative base case.
- **Stress 2 (events down 40%):** DSCR falls to **0.88x**, so the property would not cover its debt.
- **Combined (both stresses):** DSCR falls to **0.73x**. That is a CRITICAL red flag (below 0.80x, and the deal has no value-add plan).

All inputs are labeled assumptions [A], so overall confidence is **LOW**.

---

## Step 0: Property-Type Fit

This is a mixed-use, operating-business property, not stabilized multifamily. These multifamily benchmarks and checks **do not apply**:

| Multifamily check | Why it doesn't apply | What replaces it |
|---|---|---|
| Per-unit opex ranges ($/unit) | Only 5 dwelling units; most cost comes from events and kitchens | Each stream has its own direct costs, plus property-level opex in dollars |
| Price per unit ($20k–$500k) | $1.85M / 5 units = $370k/unit, which means nothing here | Cap rate on price, debt yield, NOI coverage of debt |
| Unit-based vacancy | Events and kitchens have no "units" | Each stream has its own driver: events x fee; ADR x occupancy x nights; rent x units x (1 - vacancy); stations x fee x occupancy |
| OpEx 35–55% of EGI | Direct business costs push the total ratio up (62% in base) | Property-level opex ratio: 33.5% of revenue in base |
| Agency (Fannie/Freddie) debt terms | Event, kitchen and STR income is unlikely to qualify (unverified) | Bank, debt-fund or SBA-type loan. The lender needs to confirm which income it will count |

Owner-occupied space carries zero rent (Rectory owner unit).

---

## Model Assumptions

- Purchase price: $1,850,000 [A8]
- Financing: 75% LTV = **$1,387,500** loan, 7.25%, 25-year amortization, no IO [A8]. Monthly payment $10,028.95; **annual debt service $120,347**
- Equity: $462,500. Closing costs aren't provided, so they're excluded (flagged)
- Management: 5% of total segment revenue (event fees + STR revenue + Rectory collected rent + kitchen fees). I read "revenue" as gross revenue before direct costs
- Hold period, exit cap rate and growth rates: not provided. Per the task, this is a **Year 1 stabilized snapshot plus the two stresses**. I did not build a 5-year pro forma, IRR, equity multiple or the 27-scenario matrix, because there is no exit cap or growth data and no IRR target. Those can be added once the user supplies them.
- Value-add: none

---

## 1. Revenue and NOI by Segment (Year 1, inputs as given)

| Segment | Driver | Gross revenue | Direct costs | Segment net |
|---|---|---:|---:|---:|
| Event hall | 70 events x $3,500 [A1]; 30% direct [A2] | $245,000 | $73,500 | **$171,500** |
| Schoolhouse STR | 3 units x $165 ADR x 365 x 55% [A3]; 35% direct [A4] | $99,371 | $34,780 | **$64,591** |
| Rectory | Owner unit: $0. LTR unit: $1,400 x 12 x 95% [A5] | $15,960 | $0 | **$15,960** |
| Ghost kitchens | 3 stations x $2,800 x 12 x 85% [A6]; utilities $600 x occupied station-months (30.6) | $85,680 | $18,360 | **$67,320** |
| **Total** | | **$446,011** | **$126,640** | **$319,371** |

Share of segment net: events 54%, kitchens 21%, STR 20%, Rectory 5%.

### Property-level operating expenses [A7]

| Line | Amount |
|---|---:|
| Property taxes | $28,000 |
| Insurance (incl. liquor liability and event coverage) | $42,000 |
| Common utilities | $18,000 |
| Repairs & maintenance | $24,000 |
| Management (5% of $446,011) | $22,301 |
| Reserves | $15,000 |
| **Total property opex** | **$149,301** |

### Property NOI and metrics

| Metric | Inputs as given | With 3% STR license fee (added) | Threshold (std. default) | Status |
|---|---:|---:|---:|---|
| Segment net | $319,371 | $316,390 | | |
| Property opex | $149,301 | $149,301 | | |
| **NOI** | **$170,071** | **$167,090** | | |
| Cap rate on price | 9.19% | 9.03% | n/a (no exit cap given) | n/a |
| Debt service | $120,347 | $120,347 | | |
| **DSCR** | **1.41x** | **1.39x** | 1.25x | PASS |
| Debt yield | 12.26% | 12.04% | 9% | PASS |
| Cash flow after debt | $49,723 | $46,742 | | |
| Cash-on-cash (on $462,500) | 10.75% | 10.11% | 8% | PASS |
| LTV | 75% | 75% | ≤75% | PASS |

**Added cost, not in the inputs:** St. Louis Ordinance 72095 (Board Bill 126, approved 2026-02-23) requires an STR business license and a fee of **3% of rent**, paid quarterly to the License Collector. On $99,371 that is **$2,981/yr**, and I put it in Schoolhouse direct costs. Source: City ordinance 72095 page and License Collector STR tax page (published 2026-03-13), per the local STR regulation knowledge base, accessed 2026-12-17. I recommend underwriting with the fee.

---

## 2. Stress Tests

| Case | Revenue | Direct costs | Mgmt | NOI | Cap rate | DSCR | Debt yield | Cash flow after DS | CoC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Base (as given) | $446,011 | $126,640 | $22,301 | $170,071 | 9.19% | 1.41x | 12.26% | $49,723 | 10.75% |
| Base + 3% STR fee | $446,011 | $129,621 | $22,301 | $167,090 | 9.03% | 1.39x | 12.04% | $46,742 | 10.11% |
| **S1: STR unavailable → LTR** | $389,390 | $91,860 | $19,470 | **$151,060** | 8.17% | **1.26x** | 10.89% | $30,713 | 6.64% |
| **S2: Events -40%** (as given) | $348,011 | $97,240 | $17,401 | **$106,371** | 5.75% | **0.88x** | 7.67% | -$13,977 | -3.02% |
| S2 + 3% STR fee | $348,011 | $100,221 | $17,401 | $103,390 | 5.59% | 0.86x | 7.45% | -$16,958 | -3.67% |
| **Combined S1 + S2** | $291,390 | $62,460 | $14,570 | **$87,360** | 4.72% | **0.73x** | 6.30% | -$32,987 | -7.13% |

The fee doesn't apply in S1 or Combined because there is no STR in those cases.

**How each stress was built**
- **S1:** Schoolhouse is 3 units x $1,250 x 12 x 95% = **$42,750** [A9], with no STR direct costs. Schoolhouse net falls from $64,591 to $42,750 (-$21,841). Management stays 5% and drops $2,830 because revenue is lower.
- **S2:** Event revenue is $147,000 and direct costs $44,100, so event net falls from $171,500 to $102,900 (-$68,600). Management drops $4,900.

**What the stresses show**
- **Events are the swing factor.** Each event adds about **$2,275 of NOI**: $3,500 less 30% direct costs less 5% management.
  - In the base case, DSCR stays at or above 1.25x down to **about 61 events** (63 with the STR fee). It stays at or above 1.0x down to **about 48 events** (about 50 with the fee). A drop of roughly 12% in bookings breaks a 1.25x covenant.
  - In S1 there is almost no cushion. About **70 events are needed for 1.25x**, so every booking is already spoken for. About 57 events are needed for 1.0x.
- **DSCR under 1.0x in S2 and Combined is critical.** Combined is 0.73x, below the 0.80x dealbreaker line, and the deal has no value-add plan. The flag is **CRITICAL**.
- **Loan sizing.** At 1.25x DSCR, 7.25% and 25 years, the supportable loan is:
  - Base: about $1.57M (85% LTV)
  - S1: about $1.39M (75%)
  - S2: about $0.98M (53%)
  - Combined: about $0.81M (44%)

  A lender that underwrites a conservative event volume will size well below 75% LTV.
- **Property tax risk** [A7]. A former church may have been tax-exempt, so a reassessment at sale is possible. Each extra $10,000 of tax takes about **0.08x off DSCR**. In S1, an extra $10k of tax would put DSCR at 1.17x.

### How a lender may view the income (to confirm with the lender)

| Stream | Contracted or transactional | Likely lender view (unverified) |
|---|---|---|
| Rectory LTR unit | Contracted (lease) | Real estate rent |
| Schoolhouse STR | Transactional (bookings) | Business or hospitality income, often haircut or excluded |
| Schoolhouse LTR (S1) | Contracted (leases) | Real estate rent |
| Ghost kitchens | Contracted if written as term licenses; transactional if by the slot | Could go either way. Depends on the agreement form and term |
| Event hall | Transactional | Business income, likely haircut heavily or excluded |

**Rent-only view (illustration).** Suppose a lender counts only the Rectory, the Schoolhouse as LTR, and the kitchens, all net of their costs and the full property opex. NOI is then about **-$8,000**, before any cuts to opex tied to events. Without the kitchens it is about **-$71,000**. Real-estate rent alone does not carry this property. Financing depends on how the lender treats event and kitchen income.

---

## 3. What Must Be Confirmed Before This Income Counts

### St. Louis STR status (knowledge base accessed 2026-12-17; confirm currency)

| Item | Status found | Source / date |
|---|---|---|
| Governing ordinance | **Ord. 71729 (2024)** requires an STR permit for each unit | City ordinance and STR permit pages (via KB, 2026-12-17) |
| Enforcement / new permits | A Circuit Court order (reported entered 2025-04-22, extended 2025-05-05) bars enforcement of 71729. The City **paused permit applications, inspections, issuance and fees**. The City notice gives no end date | City court-order notice (body dated 2025-05-05); HOA Weekly (2026-09-12) |
| Event ban | Under 71729, STR units may not be rented as reception, party, meeting or event space, and the permit holder may not provide food service | City STR permit page |
| TIF / abatement bar | 71729 denies permits for units on parcels or in structures **actively benefiting from TIF or tax abatement** | City STR permit page |
| License fee | Ord. 72095: 3% of rent, quarterly. Whether the 71729 injunction affects it is **not stated** | Ord. 72095 page; License Collector page (2026-03-13) |
| Other taxes | State and local sales and lodging taxes may apply. **Unverified** | CPA |

**Effect on the underwrite.** No STR permit can be obtained today. If the injunction is lifted, the ordinance can be enforced again, and then the event ban and the TIF/abatement bar apply. **Treat STR income as unverified and use Stress 1 (LTR) as the alternative base case until permit status is confirmed in writing.** On that basis the deal is at 1.26x DSCR with little room left.

### Confirmation list

| # | Item to confirm | Why it matters | Who confirms | Severity |
|---|---|---|---|---|
| 1 | Current docket status of the Ord. 71729 injunction, and written City confirmation of current STR practice | STR income ($64.6k net) only counts if it can lawfully be permitted | Land-use attorney; City STR permit office (in writing, dated) | **Critical** |
| 2 | Whether the parcel or structures have TIF, tax abatement or affordable-housing covenants | These would disqualify STR permits once 71729 is enforced | Attorney; title company; City Assessor | **Critical** |
| 3 | Conflict between the event ban and campus use: STR guests and events on the same site | The STR permit could be lost; need separate agreements and house rules | Land-use attorney | High |
| 4 | Whether the 72095 STR license fee applies during the injunction, and who remits lodging and sales tax (platform or operator) | Net STR revenue; successor liability | CPA; City License Collector | High |
| 5 | Zoning for each use: assembly/event, STR, commercial kitchen, residential. Conforming or legal nonconforming status for a former church. Historic district overlay (unverified) | Decides whether event, kitchen and STR income can legally exist | Zoning administrator; land-use attorney | **Critical** |
| 6 | Certificate of occupancy for the event hall with posted assembly capacity, plus fire-code compliance (sprinklers, egress) | Event income ($171.5k net) needs assembly occupancy | Building Division; Fire Marshal | **Critical** |
| 7 | Liquor licensing structure: venue license, caterer's license or temporary permits | Event revenue and the liquor liability coverage depend on it | Attorney; City Excise Division / state liquor control | High |
| 8 | Event booking history: count, average fee, cancellations, seasonality, deposits held | A1 drives 54% of segment net. About 12% fewer events breaks 1.25x | Seller (booking records, bank deposits); buyer's accountant | **Critical** |
| 9 | Event direct costs (30%) and noise or hours limits | Margin per event | Property/event manager; City (noise ordinance) | Medium |
| 10 | Kitchen license agreements: form (lease or license), term, slot schedule, equipment ownership, maintenance split (hood, grease trap, pest), who holds the food permit, insurance and indemnity | Kitchen income ($67.3k) and lender treatment | Real estate attorney (decides lease vs license); City/County Health Dept | High |
| 11 | Hood, fire suppression and grease-trap compliance, plus metering for each station | Permit to operate; the $600/station utility figure | Fire Marshal; Health Dept; MEP engineer | High |
| 12 | Actual STR performance (ADR, occupancy) and the 35% direct-cost figure | A3/A4 have no AirDNA or operating data | STR operator / market data provider; property manager | Medium |
| 13 | Schoolhouse LTR rent ($1,250) and Rectory rent ($1,400) | Rent levels in S1 and the base case | Broker rent comps; appraiser | Medium |
| 14 | Property tax after sale: prior exemption status, reassessment, mill rate | A7. Each +$10k of tax = -0.08x DSCR | City Assessor; tax consultant / CPA | High |
| 15 | Insurance quote for the combined program (property, GL, liquor, event, STR, kitchen tenant requirements) | $42k is a placeholder; a hard market is possible | Insurance broker / insurer | High |
| 16 | Lender treatment of the owner-occupied Rectory unit, and of event, STR and kitchen income as business income vs rent | Loan program, sizing and haircuts | Lender | **Critical** |
| 17 | Loan quote: rate, amortization, DSCR covenant, reserves | A8 is illustrative | Lender / mortgage broker | High |
| 18 | Title: liens, easements, deed restrictions on use from church ownership (e.g., reverter clauses, unverified) | Religious-use restrictions can block events or STR | Title company; real estate attorney | High |
| 19 | Seller's operating statements and NOI | No seller NOI was given, so the ±15% check against it couldn't be run | Seller; buyer's accountant | High |

---

## Quality Checks

- NOI = segment net - property opex in every case (checked).
- DSCR = NOI / $120,347 (checked).
- Cap rate of 9.19% is within the 2–15% range. Base DSCR of 1.41x is within the 0.5–5.0 range.
- DSCR falls below 1.0x in S2 and Combined. That is a critical risk.
- Combined DSCR of 0.73x is below the 0.80x dealbreaker line. **CRITICAL.**
- Seller NOI was not provided, so I couldn't check variance against it.
- Total cost ratio is 62% of revenue. It is driven by business direct costs. The property-level ratio is 33.5%.
- Every input is an assumption and is listed below.

## Confidence

```json
{
  "confidence_level": "LOW",
  "confidence_score": 0.3,
  "factors": [
    {"factor": "All revenue, cost and deal inputs are labeled assumptions with no operating history", "impact": "negative", "weight": 0.4},
    {"factor": "STR permit program paused by court order; no permits obtainable as of 2026-12-17", "impact": "negative", "weight": 0.25},
    {"factor": "Event income (54% of segment net) is transactional and unverified", "impact": "negative", "weight": 0.2},
    {"factor": "Arithmetic is fully traceable and stresses were run as specified", "impact": "positive", "weight": 0.15}
  ],
  "uncertainty_flags": [
    {"field_name": "event_volume_fee", "reason": "assumed", "impact": "A1: 70 x $3,500; drives DSCR; no booking history"},
    {"field_name": "event_direct_cost_pct", "reason": "assumed", "impact": "A2: 30% placeholder"},
    {"field_name": "str_units_adr_occupancy", "reason": "assumed", "impact": "A3: no market or operating data"},
    {"field_name": "str_direct_cost_pct", "reason": "assumed", "impact": "A4: 35% placeholder"},
    {"field_name": "str_permit_status", "reason": "unverified", "impact": "Ord. 71729 enforcement enjoined; permits paused; STR income may not be countable"},
    {"field_name": "str_license_fee", "reason": "estimated", "impact": "Ord. 72095 3% fee added; not in inputs; shown both ways"},
    {"field_name": "rectory_rent", "reason": "assumed", "impact": "A5: no comps"},
    {"field_name": "kitchen_fee_occupancy_utilities", "reason": "assumed", "impact": "A6: no signed licenses"},
    {"field_name": "property_taxes", "reason": "assumed", "impact": "A7: possible reassessment after prior church exemption"},
    {"field_name": "property_opex_lines", "reason": "assumed", "impact": "A7: insurance, utilities, R&M, reserves placeholders"},
    {"field_name": "management_base", "reason": "assumed", "impact": "5% applied to gross segment revenue before direct costs"},
    {"field_name": "loan_terms", "reason": "assumed", "impact": "A8: illustrative, not a quote; closing costs excluded from equity"},
    {"field_name": "stress_inputs", "reason": "assumed", "impact": "A9: $1,250 LTR rent; events -40%"},
    {"field_name": "zoning_co_liquor", "reason": "unverified", "impact": "Event, kitchen and STR uses not confirmed as permitted"}
  ]
}
```

## Base Case Verdict

**MARGINAL.** As given, the property clears 1.25x DSCR, 9% debt yield and 8% cash-on-cash. But that result rests on STR income that can't currently be permitted (Ord. 71729 is paused under court order) and on 70 events a year with no booking history.

- With the Schoolhouse on long-term rental (the prudent base until permits are confirmed), DSCR is 1.26x and the event-volume cushion is gone.
- A 40% event drop pushes DSCR below 1.0x.
- Both stresses together give 0.73x, which is a CRITICAL flag.

Before relying on the 75% LTV structure, do three things:
1. Verify event booking history.
2. Get written confirmation of STR permit status and TIF/abatement status.
3. Confirm how the lender will treat event and kitchen income.

Otherwise, size the loan to the S1 or S2 NOI. At 1.25x that is roughly a $0.98M–$1.39M loan, or 53–75% LTV.

Not legal, tax or financial advice. Items marked for an attorney, CPA, lender or insurer need their review.
