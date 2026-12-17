# Financial Model: 9th Street Abbey (1804-1808 S 9th St, St. Louis, MO 63104)
## Generated: 2026-12-17
## Status: MARGINAL. The base case clears 1.25x DSCR, but only if the STR and event income is real. It fails if events drop 40%, and the STR income can't currently be permitted.

**Bottom line:** As given, the property produces about **$167,100 NOI**. That's a **9.03% cap rate** on $1.85M and **1.39x DSCR** on a $1,387,500 loan. I added the St. Louis 3% STR license fee, which the inputs left out. Events supply over half of segment net income, so they decide whether the loan is covered. A 40% cut in event revenue takes DSCR to **0.86x**. Losing STR permits by itself keeps DSCR at **1.26x**, just above 1.25x. With both stresses together, DSCR falls to **0.73x**, which is below the 0.80x critical line. Every operating input is an assumption [A]. None of this income should be counted until the items in Section 7 are confirmed.

---

### 1. Property Type Fit (Step 0)

This is a mixed-use campus whose income comes mostly from operating businesses. The skill's multifamily tests mostly don't apply:

| Multifamily check | Applies? | What I used instead |
|---|---|---|
| Per-unit opex benchmarks, price per unit ($20k-$500k) | No | Each segment carries its own direct costs, then property-level opex. Price is tested on cap rate and DSCR only. |
| Unit-based vacancy (5-7%) | Only for the Rectory rental and the LTR stress | Events: booking count. STR: occupancy x ADR. Kitchens: station occupancy. |
| OpEx 35-55% of EGI | Partly | Property-level opex is 33% of revenue. With segment direct costs it is 62%, which is normal for a business with operating costs. |
| Agency multifamily debt terms | No | Assume a bank or commercial loan. A lender may size the loan on rent-like income only (see Section 5). |
| 5-year IRR / equity multiple | Not computed | The inputs give no growth rates, exit cap, hold period or closing costs. I didn't invent them. This is a stabilized Year-1 underwrite. |

Each income stream is built on its own driver below. The owner's Rectory unit carries **zero rent**.

---

### 2. Model Assumptions

- Purchase price: $1,850,000 [A8]
- Loan: 75% LTV = **$1,387,500**, 7.25%, 25-year amortization, no IO [A8]
- Monthly payment: $10,028.95. Annual debt service: **$120,347**
- Equity: $462,500, before closing costs (none were given)
- Management: 5% of total gross segment revenue [A7]
- **Added by me:** a 3% STR license fee on STR revenue, under City Ord. 72095 (approved 2026-02-23; License Collector page published 2026-03-13; per the Local STR Regulation knowledge base, accessed 2026-12-17). The STR direct-cost input (35%) covers platform, cleaning, supplies and management. It doesn't mention this fee. State and local sales and lodging taxes are **not modeled**; I assume guests pay them as pass-throughs, and a CPA should confirm.

---

### 3. Revenue and NOI by Segment (Base Case, Year 1)

| Segment | Driver | Gross revenue | Direct costs | Segment net |
|---|---|---:|---:|---:|
| Event hall | 70 events x $3,500 [A1]; costs 30% [A2] | $245,000 | $73,500 | **$171,500** |
| Schoolhouse STR | 3 units x $165 ADR x 365 x 55% [A3]; costs 35% [A4] + 3% license fee | $99,371 | $37,761 | **$61,610** |
| Rectory | Owner unit $0 + 1 unit x $1,400 x 12 x 95% [A5] | $15,960 | $0 | **$15,960** |
| Ghost kitchens | 3 stations x $2,800 x 12 x 85% [A6]; utilities $600 x occupied station-months | $85,680 | $18,360 | **$67,320** |
| **Total** | | **$446,011** | **$129,621** | **$316,390** |

Events are 54% of segment net, kitchens 21%, STR 19% and the Rectory 5%.

**Property level**

| Line | Amount |
|---|---:|
| Total segment net | $316,390 |
| (-) Property taxes [A7] | $28,000 |
| (-) Insurance, incl. liquor and event liability [A7] | $42,000 |
| (-) Common utilities [A7] | $18,000 |
| (-) R&M [A7] | $24,000 |
| (-) Management, 5% of $446,011 | $22,301 |
| (-) Reserves [A7] | $15,000 |
| **= Property NOI** | **$167,090** |
| (-) Debt service | $120,347 |
| = Cash flow before tax | $46,743 |

Without the license fee, as the inputs literally read, NOI would be $170,071 and DSCR 1.41x.

---

### 4. Returns and Stress Tests

| Metric | Base | Stress 1: STR becomes LTR | Stress 2: events -40% | Combined (1 + 2) |
|---|---:|---:|---:|---:|
| Event net | $171,500 | $171,500 | $102,900 | $102,900 |
| Schoolhouse net | $61,610 | $42,750 (3 x $1,250 x 12 x 95%) | $61,610 | $42,750 |
| Rectory net | $15,960 | $15,960 | $15,960 | $15,960 |
| Kitchens net | $67,320 | $67,320 | $67,320 | $67,320 |
| Total revenue | $446,011 | $389,390 | $348,011 | $291,390 |
| Management (5%) | $22,301 | $19,470 | $17,401 | $14,570 |
| **NOI** | **$167,090** | **$151,060** | **$103,390** | **$87,360** |
| Cap rate on $1.85M | 9.03% | 8.17% | 5.59% | 4.72% |
| **DSCR** | **1.39x** | **1.26x** | **0.86x** | **0.73x** |
| Debt yield | 12.0% | 10.9% | 7.5% | 6.3% |
| Cash-on-cash (on $462.5k) | 10.1% | 6.6% | -3.7% | -7.1% |
| Cash flow after debt | $46,743 | $30,713 | -$16,957 | -$32,987 |
| Loan supported at 1.25x | $1.54M (83% LTV) | $1.39M (75%) | $0.95M (52%) | $0.81M (44%) |

**Results against the standard thresholds** (DSCR 1.25x, CoC 8%, debt yield 9%):

- **Base:** passes DSCR, debt yield and cash-on-cash.
- **Stress 1:** passes DSCR by 0.005x, which is marginal. Cash-on-cash of 6.6% is below the 8% target.
- **Stress 2:** fails. DSCR is under 1.0x and cash flow is negative.
- **Combined:** **CRITICAL.** DSCR of 0.73x is below the 0.80x dealbreaker line. There is no value-add thesis to offset it.

**How much room the events leave.** Each lost event costs about $2,275 of NOI ($3,500 less 30% direct costs less 5% management).
- **Base case:** DSCR hits 1.25x at about **63 events** and 1.0x at about **49 events**.
- **Stress 1 (Schoolhouse on LTR):** DSCR is already at 1.25x with 70 events, so one lost event breaks 1.25x. DSCR hits 1.0x at about **56 events**.

**Key sensitivities:** event count and fee first, then STR permit status and occupancy. Kitchen occupancy matters less. Taxes are the main swing in opex, if the parcel is reassessed after church ownership.

---

### 5. Lender View of Each Stream (to confirm with the lender)

| Stream | Contracted or transactional | Likely lender treatment |
|---|---|---|
| Event hall | Transactional bookings | **Business income.** May be excluded or heavily haircut. |
| Schoolhouse STR | Transactional nightly stays | **Business income**, and unpermitted at the moment |
| Ghost kitchens | Monthly licenses, none signed yet | Mixed. It is closer to rent if papered as term licenses with an operator credit. |
| Rectory rental unit | Lease | Real estate rent |
| Rectory owner unit | Owner use | No income. Owner occupancy may trigger lender rules. |

Only about 5% of segment net is plain lease income, and 26% even if the kitchens count. A lender that sizes only on rent-like income would support far less than a 75% LTV loan. Get the lender's sizing approach before relying on $1.39M.

---

### 6. STR Regulatory Status (St. Louis)

Source: Local STR Regulation knowledge base, accessed 2026-12-17. I could not independently re-verify any of this today, so each point needs a current, dated confirmation.

- **Ordinance 71729 (2024)** requires a permit for each STR unit. A court order, reported as entered 2025-04-22 and extended 2025-05-05 in the Circuit Court of the City of St. Louis, bars enforcement. The City has **paused permit applications and issuance**, with no end date stated. **The Schoolhouse can't get STR permits today.** The ordinance could become enforceable again if the injunction is lifted.
- **Event ban:** under Ord. 71729, an STR unit may not be rented as reception, party or meeting space, and the permit holder may not provide food service. The site combines an event hall, STR units and commercial kitchens, so this is a direct use conflict for an attorney.
- **TIF and abatement bar:** Ord. 71729 denies permits for parcels actively benefiting from TIF or tax abatement. The parcel's status is **unverified**.
- **Ord. 72095:** 3% STR license fee, underwritten above.

Until these are confirmed, **Stress 1 (LTR) is the appropriate base case for lending**. On that basis NOI is $151,060 and DSCR 1.26x.

---

### 7. What Must Be Confirmed Before This Income Counts

| # | Item | Affects | Severity | Who confirms |
|---|---|---|---|---|
| 1 | STR permit availability, injunction docket status, re-enforcement risk under Ord. 71729 | STR income ($61.6k net) | **Critical** | Land-use attorney; City STR permit office, in writing and dated |
| 2 | Whether the parcel has TIF or tax abatement, which would bar STR permits | STR income; taxes | **Critical** | Title company; assessor; attorney |
| 3 | Zoning allows assembly/event use; certificate of occupancy and posted capacity for the church hall | Event income ($171.5k net) | **Critical** | Zoning staff; building division; attorney |
| 4 | Liquor licensing model (venue license, caterer's license or temporary permits) | Event income; insurance | High | Attorney; state and city liquor authorities |
| 5 | Event booking history, contracts, cancellations, seasonality (no history provided) | 70 events at $3,500 [A1], 30% costs [A2] | **Critical**, because DSCR hits 1.25x at about 63 events | Seller (booking records, bank deposits); buyer's operator |
| 6 | STR operating data or AirDNA comps for ADR and occupancy | $165 / 55% [A3], 35% costs [A4] | High | Market data provider; STR manager |
| 7 | Conflict between the STR event ban and the event hall: separate agreements and house rules | STR and event use | High | Attorney |
| 8 | Signed kitchen licenses; who holds the food permits (owner or each brand); hood, fire suppression, grease trap | Kitchen income ($67.3k net) | High | Attorney; health department; fire marshal |
| 9 | Whether kitchen utilities are submetered or landlord-paid at $600/station | Kitchen net | Medium | Property manager; utility provider |
| 10 | Lease vs license classification for the event, kitchen and STR agreements | Remedies; lender treatment | High | Attorney (not decided here) |
| 11 | Property tax reassessment if the parcel was exempt under church ownership | $28k tax line [A7] | High | Assessor; tax consultant or CPA |
| 12 | Insurance quote for event, liquor, STR and kitchen exposures, with owner as additional insured on user policies | $42k [A7] | High | Insurance broker or insurer |
| 13 | STR license fee remittance, sales and lodging taxes, successor tax liability | STR net | Medium | CPA; License Collector |
| 14 | Lender sizing on business income, and owner-occupancy rules for the Rectory | Loan amount and DSCR test | **Critical** | Lender |
| 15 | Rectory rent comp ($1,400) and LTR comp ($1,250) for the Schoolhouse | Rectory and Stress 1 | Medium | Broker; leasing comps |
| 16 | Adequacy of the 5% management fee for an active event and STR operation | Opex | Medium | Operator or property manager |

---

### 8. Quality Checks

- NOI = revenue - direct costs - opex in every case (verified).
- DSCR = NOI / $120,347 (verified).
- Cap rates are 4.7% to 9.0%, within the 2-15% range.
- DSCR falls below 1.0x in Stress 2 and the combined case (flagged).
- All operating inputs are assumptions [A1-A9]. The added license fee is the only figure not in the inputs; its source is cited above.

### 9. Confidence: LOW

```json
{
  "confidence_level": "LOW",
  "confidence_score": 0.3,
  "factors": [
    {"factor": "Every income and expense input is a placeholder assumption with no operating history", "impact": "negative", "weight": 0.4},
    {"factor": "STR permits paused under court order; parcel TIF/abatement status unknown", "impact": "negative", "weight": 0.25},
    {"factor": "Over half of net income is event business income a lender may exclude", "impact": "negative", "weight": 0.2},
    {"factor": "Arithmetic and debt service fully reproducible", "impact": "positive", "weight": 0.15}
  ],
  "uncertainty_flags": [
    {"field": "event_revenue", "reason": "assumed: 70 x $3,500, no booking history", "confidence": "LOW"},
    {"field": "str_revenue", "reason": "assumed ADR/occupancy; permits unavailable", "confidence": "LOW"},
    {"field": "kitchen_revenue", "reason": "assumed: no signed licenses", "confidence": "LOW"},
    {"field": "property_taxes", "reason": "assumed: possible reassessment from exempt status", "confidence": "LOW"},
    {"field": "insurance", "reason": "assumed: no quote", "confidence": "MEDIUM"},
    {"field": "str_license_fee", "reason": "added from knowledge base, Ord. 72095; applicability to this operator unverified", "confidence": "MEDIUM"},
    {"field": "loan_terms", "reason": "illustrative, not a quote; lender treatment of business income unknown", "confidence": "LOW"}
  ]
}
```

### Base Case Verdict
**MARGINAL.** The base case passes at 1.39x DSCR and a 9.0% cap rate, but it rests on unproven event volume and on STR income that can't currently be permitted. On the lender-appropriate LTR basis, DSCR is 1.26x with almost no room for lost events. A 40% event decline breaks debt coverage, and the combined stress hits the critical 0.80x line. Before going further, get booking evidence, the assembly occupancy and STR permit positions, and the lender's sizing approach. A lower loan amount (about $1.39M on LTR income, or about $0.95M to survive the event stress at 1.25x) would be the defensive structure.

Not legal, tax or financial advice. Items marked for an attorney, CPA, lender or insurer need their review.
