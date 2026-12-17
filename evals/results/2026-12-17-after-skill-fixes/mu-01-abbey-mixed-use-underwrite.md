# Financial Model: 9th Street Abbey (1804-1808 S 9th St, St. Louis, MO 63104)
## Generated: 2026-12-17
## Status: FAIL on stress. The base case passes on DSCR (1.41x). STR-to-LTR alone is marginal (1.26x). An event decline of 40% breaks coverage (0.88x).
## Confidence: LOW. Every operating and deal input is an assumption [A]. There is no booking history, no signed license, and no permit evidence.

---

## 1. Property Type Fit: What Changes From a Multifamily Model

This is a four-stream mixed-use operating property, not stabilized multifamily. These multifamily checks **do not apply**, and this is what replaces them:

| Multifamily check | Why it does not fit here | Replaced with |
|---|---|---|
| Per-unit opex ranges and price per unit | There are only 5 residential units, one of them owner-occupied. Most of the income is non-residential. | Opex is built per segment (direct costs) plus a property-level opex block. Price is judged on NOI and cap rate only. |
| Unit-based vacancy and loss-to-lease | Events, STR nights and kitchen stations each have their own utilization driver. | Each stream has its own driver: events x fee, ADR x occupancy x nights, rent x units x (1 - vacancy), stations x fee x occupancy. |
| OpEx at 35–55% of EGI | Direct operating costs of the businesses inflate the ratio. | I report direct costs and property opex separately. All-in costs are 62% of revenue in the base case, which is expected for operating income. |
| Agency multifamily debt terms | No agency lender will finance this. Expect bank, SBA or debt-fund terms. | 75% LTV / 7.25% / 25-yr amortization is used as given [A8]. Whether a lender will size on this income is an open question (Section 7). |
| Loss-to-lease, concessions, RUBS | Not relevant here. | Omitted. |

**Owner-occupied Rectory unit carries $0 rent** in every case.

---

## 2. Model Assumptions

| Item | Value | Source |
|---|---|---|
| Purchase price | $1,850,000 | [A8] assumption |
| Loan | 75% LTV = $1,387,500; 7.25%; 25-yr amortization; no IO | [A8] assumption, not a quote |
| Monthly / annual debt service | $10,029 / **$120,347** | Calculated |
| Equity | $462,500 (excludes closing costs, which were not provided) | Calculated; closing costs unknown |
| Hold period, exit cap, growth rates | **Not provided** | No IRR, equity multiple or 5-year pro forma was built (see Section 6) |
| Management | 5% of total revenue (gross, after vacancy) | [A7] |
| Property opex (fixed) | Taxes $28,000; insurance $42,000; common utilities $18,000; R&M $24,000; reserves $15,000 = **$127,000** | [A7] placeholder |
| Value-add | None modeled | — |

---

## 3. Year 1 Revenue and NOI by Segment (Base Case)

| Segment | Driver | Gross revenue | Direct costs | Segment net (before mgmt and property opex) | Less 5% mgmt | Contribution | Share of contribution |
|---|---|---:|---:|---:|---:|---:|---:|
| Event hall (former church) | 70 events x $3,500 [A1] | $245,000 | $73,500 (30%) [A2] | $171,500 | $12,250 | $159,250 | **53.6%** |
| Schoolhouse STR | 3 units x $165 ADR x 365 x 55% [A3] | $99,371 | $34,780 (35%) [A4] | $64,591 | $4,969 | $59,623 | 20.1% |
| Rectory | 1 LTR unit x $1,400 x 12 x 95% [A5]; owner unit $0 | $15,960 | — | $15,960 | $798 | $15,162 | 5.1% |
| Ghost kitchens | 3 stations x $2,800 x 12 x 85% [A6] | $85,680 | $18,360 (landlord utilities, $600/occupied station/mo) [A6] | $67,320 | $4,284 | $63,036 | 21.2% |
| **Total** | | **$446,011** | **$126,640** | **$319,371** | **$22,301** | **$297,071** | 100% |

### Property-Level Operating Statement

| Line | Base case |
|---|---:|
| Total revenue (after Rectory/kitchen vacancy) | $446,011 |
| (-) Segment direct costs | ($126,640) |
| = Segment net income | $319,371 |
| (-) Property taxes | ($28,000) |
| (-) Insurance (incl. liquor liability and event coverage) | ($42,000) |
| (-) Common utilities | ($18,000) |
| (-) Repairs & maintenance | ($24,000) |
| (-) Management, 5% of revenue | ($22,301) |
| (-) Replacement reserves | ($15,000) |
| = Total property opex | ($149,301) |
| **= Net Operating Income** | **$170,071** |
| (-) Debt service | ($120,347) |
| **= Cash flow before tax** | **$49,723** |

Arithmetic check: $319,371 - $149,301 = $170,071. DSCR = $170,071 / $120,347 = 1.41x. Both tie.

---

## 4. Returns Summary (Base Case, Year 1)

Thresholds are the skill's standard defaults, because none were provided.

| Metric | Value | Threshold | Status |
|---|---:|---:|---|
| Cap rate on price (NOI / $1.85M) | **9.19%** | n/a (no exit cap given) | Within the 2–15% sanity range |
| DSCR (75% LTV) | **1.41x** | >= 1.25x | PASS |
| Debt yield | 12.26% | >= 9% | PASS |
| Cash-on-cash | 10.75% | >= 8% | PASS |
| LTV | 75% | <= 75% | PASS (at the limit) |
| 5-yr IRR / equity multiple | Not calculated | 15% / 1.8x | Not run: no exit cap, growth or hold inputs |

The 9.19% cap rate only looks healthy because more than half of the contribution comes from one unproven operating business.

---

## 5. Stress Tests

| Metric | Base | Stress 1: STR to LTR | Stress 2: Events -40% | Combined (1 + 2) |
|---|---:|---:|---:|---:|
| Event revenue / direct costs | $245,000 / $73,500 | $245,000 / $73,500 | $147,000 / $44,100 | $147,000 / $44,100 |
| Schoolhouse revenue / direct costs | $99,371 / $34,780 | $42,750 / $0 (3 x $1,250 x 12 x 95%) | $99,371 / $34,780 | $42,750 / $0 |
| Rectory revenue | $15,960 | $15,960 | $15,960 | $15,960 |
| Kitchen revenue / utilities | $85,680 / $18,360 | $85,680 / $18,360 | $85,680 / $18,360 | $85,680 / $18,360 |
| **Total revenue** | $446,011 | $389,390 | $348,011 | $291,390 |
| Management (5%) | $22,301 | $19,470 | $17,401 | $14,570 |
| **NOI** | **$170,071** | **$151,060** | **$106,371** | **$87,360** |
| Cap rate on price | 9.19% | 8.17% | 5.75% | 4.72% |
| **DSCR** | **1.41x** | **1.26x** | **0.88x** | **0.73x** |
| Debt yield | 12.26% | 10.89% | 7.67% | 6.30% |
| Cash flow after debt | $49,723 | $30,713 | ($13,977) | ($32,987) |
| Cash-on-cash | 10.75% | 6.64% | -3.02% | -7.13% |
| Status | PASS | MARGINAL (DSCR clears 1.25x by 0.01x; CoC below 8%) | **FAIL** (DSCR < 1.0x) | **FAIL, CRITICAL** (DSCR < 0.80x) |

**Readings**

- **Stress 1 (no STR permits)** costs $19,011 of NOI (-11%). The long-term rent of $1,250 recovers about two-thirds of the STR net, because STR direct costs take 35% of revenue. At these assumptions, STR beats LTR only when occupancy is above about 37%. The deal survives this stress, just barely.
- **Stress 2 (events -40%)** costs $63,700 of NOI (-37%) and pushes DSCR below 1.0x. Every event lost costs about $2,275 of NOI ($3,500 x (1 - 30% direct - 5% mgmt)).
  - **DSCR 1.25x breakeven:** about 61 events/yr (-12% from 70).
  - **DSCR 1.00x breakeven:** about 48 events/yr (-31% from 70).
- **Combined:** DSCR 0.73x hits the skill's CRITICAL dealbreaker (< 0.80x with no value-add thesis). The deal needs about $33,000/yr of equity support to pay debt service.
- **Without event income entirely**, NOI is about $10,800 with STR and about -$8,200 with LTR in the Schoolhouse. The real-estate-rent streams on their own do not cover property opex, let alone debt. The asset is underwritten as an event business with some housing and kitchen income attached.
- **Supportable loan at 1.25x DSCR (same rate and amortization):** $1.57M base (85% LTV), $1.39M Stress 1 (75%), $0.98M Stress 2 (53%), $0.81M combined (44%). If a lender haircuts or excludes event income, expect proceeds well below 75% LTV.
- **Taxes:** each $10,000 of added opex reduces DSCR by about 0.08x. The $28,000 tax line is a placeholder [A7]. If the parcel was exempt under church ownership, reassessment on sale could raise it materially. The St. Louis assessment ratios and the levy rate are **unverified**.

### Why the 27-scenario matrix was not run

The Scenario Analyst grid varies rent growth, expense growth and exit cap over a 5-year hold. None of those inputs were provided, and the Year 1 risk here is the existence of income streams, not their growth rate. I ran the two stresses requested plus the combined case and breakevens. A 27-scenario run should follow once hold period, exit cap and growth assumptions are set.

---

## 6. Key Sensitivities

1. **Event volume and fee (A1).** This is the largest driver. It is 54% of contribution, and a 31% shortfall breaks 1.0x DSCR.
2. **STR permit availability (A3).** This is a binary risk worth about $19,000 of NOI, which is about 0.16x DSCR.
3. **Property taxes after a change in exempt status (A7).** Size unknown; 0.08x DSCR per $10,000.
4. **Kitchen occupancy and licenses (A6).** Each station is worth about $24,700/yr net, about 0.21x DSCR.
5. **Insurance ($42,000) for assembly, liquor, STR and commercial kitchen cover in one building (A7).** A quote is needed.

---

## 7. What Must Be Confirmed Before This Income Can Be Counted

### Arrangement Map

| Space | Use | Agreement form | Lease or license (attorney to confirm) | Permit status | Source / date |
|---|---|---|---|---|---|
| Former church | Event hall (assembly) | Facility use / rental agreement: not provided | Likely a license, but **attorney to confirm** | Assembly occupancy, posted capacity and liquor arrangement **unverified** | None; unverified |
| Schoolhouse | 3 STR units | Booking terms / house rules: not provided | Transient occupancy, **attorney to confirm** | **STR ordinance not verified.** The applicable City of St. Louis STR ordinance, permit availability, any party/event ban, and any TIF or abatement bar for this parcel are all unknown. | None; unverified |
| Rectory | Owner unit + 1 LTR unit | Residential lease: not provided | Lease (residential) | Residential occupancy, plus lender owner-occupancy rules, **unverified** | None; unverified |
| Kitchen building | 3 licensed ghost-kitchen stations | Kitchen license agreements: **not signed** [A6] | License vs lease, **attorney to confirm** | Food permits (owner vs each brand), hood, fire suppression and grease trap **unverified** | None; unverified |

### Income Characterization

| Stream | Contracted or transactional | Lender view (to confirm) | Status for underwriting |
|---|---|---|---|
| Events | Transactional; seasonal; cancellations unknown | Likely **business income**. Likely to be haircut or excluded. | Unproven. Show the deal with and without it. |
| STR | Transactional | Likely **business income**. Excluded if unpermitted. | Unproven until the permit is confirmed. Underwrite at the LTR fallback. |
| Rectory LTR | Contracted (lease) | Real estate rent | Countable once a lease and rent comps exist |
| Ghost kitchens | Contracted if multi-month licenses are signed; otherwise transactional | Lender may treat as business or license income, **to confirm** | Unproven until licenses are signed |

### Confirmation Checklist and Who Confirms

| # | Item to confirm | Why it matters | Severity | Who confirms |
|---|---|---|---|---|
| 1 | **St. Louis STR ordinance**: ordinance number or code section, whether new permits are issued, any party/event ban, any bar for parcels with TIF or tax abatement, any pending court challenge. Each needs a source and date. | Without a permit, the $64,600 STR net is not income. Stress 1 becomes the base case. | **CRITICAL** | Land-use attorney; City of St. Louis permitting / Building Division |
| 2 | **STR-next-to-event-venue conflict**: whether an STR event ban or the house rules conflict with late-night events on the same campus | A use conflict could put one stream at risk | HIGH | Land-use attorney |
| 3 | **Zoning for each use**: assembly/event, STR, commercial kitchen, residential | Income from a non-permitted use cannot be counted | **CRITICAL** | Land-use attorney; Planning & Urban Design / zoning administrator; title company zoning endorsement |
| 4 | **Certificate of occupancy and posted assembly capacity for the church**, plus fire-code compliance (sprinklers, egress, alarms) | Capacity limits event size and the fee. No assembly CO means no events. | **CRITICAL** | Building/fire officials; architect or code consultant; buyer's attorney |
| 5 | **Liquor structure**: venue license vs caterer's license vs per-event permits | Affects marketability, the $3,500 fee and insurance | HIGH | Liquor-licensing attorney; City excise / Missouri liquor control |
| 6 | **Event booking history**: 24+ months of events, fees, cancellations, seasonality, contract form, deposits | A1 and A2 drive 54% of the contribution. The 1.0x DSCR breakeven is 48 events. | **CRITICAL** | Seller (documents), verified by buyer's accountant/CPA; lender's underwriter |
| 7 | **Event direct costs (30%)** and whether 5% management covers an event operation (it likely does not; a third-party venue manager typically costs more) | Understated costs inflate NOI | HIGH | Operator/venue manager quote; CPA |
| 8 | **Kitchen licenses**: signed agreements, term, fee, exclusivity, equipment ownership, maintenance split (hood, grease, pests), removal on default | A6 is unsigned. Contract form decides lender treatment and remedies. | HIGH | Commercial attorney (form and lease vs license); seller/operator (signed agreements) |
| 9 | **Kitchen food permits**: whether each brand or the owner holds the health permit; hood and suppression inspections; utility metering | Brands under the owner's permit without an allocation agreement is a red flag | HIGH | City of St. Louis Department of Health; fire marshal; attorney |
| 10 | **Property tax status**: whether the parcel was exempt under church ownership, and the post-sale assessment and levy | The $28,000 placeholder could be materially low | HIGH | CPA / property-tax consultant; City Assessor and Collector |
| 11 | **Any TIF, abatement, historic tax credit or financing covenant** on the parcel | Could bar STR use or restrict events and sale | HIGH | Title company (commitment); attorney |
| 12 | **Insurance quote** for combined assembly, liquor liability, STR, commercial kitchen and residential use, plus additional-insured requirements on event users and kitchen brands | The $42,000 is a placeholder. A gap leaves the owner exposed. | HIGH | Insurance broker / insurer |
| 13 | **Lender treatment**: which streams count, haircuts, owner-occupancy rules for the Rectory, max LTV and DSCR test | Base-case proceeds depend on events and STR counting. Lender sizing could fall to roughly 45–55% LTV if those streams are excluded. | **CRITICAL** | Lender / mortgage broker |
| 14 | **Market support**: STR ADR and occupancy comps (A3), LTR comps for the Rectory and Schoolhouse (A5, A9), event-venue fee comps | All revenue inputs are assumptions | MEDIUM | Appraiser; broker; STR data provider |
| 15 | **Title, survey and campus parcels** (1804–1808 spans multiple addresses): all parcels in the deal, access, easements, any church-related deed restrictions | A deed restriction on use or a missing parcel would undercut the plan | HIGH | Title company; surveyor; real estate attorney |
| 16 | **Owner-occupied unit**: separate utilities and access; tax classification of a mixed residential/commercial parcel | Owner use must stay at $0 rent. It affects tax class and lender rules. | MEDIUM | CPA; lender; attorney |

---

## 8. Base Case Verdict

**FAIL, with a CRITICAL flag in the combined stress.** The base case shows a 9.19% cap rate and 1.41x DSCR on a 75% LTV loan. That depends on an event business generating 54% of contribution and on STR permits that are not verified.

- Stress 1 alone leaves DSCR at 1.26x, which is marginal.
- A 40% event shortfall drops DSCR to 0.88x.
- Both stresses together drop it to 0.73x, which is below the 0.80x dealbreaker line.
- With no event income at all, the property does not cover its own operating costs.

Before price or leverage can be supported, items 1, 3, 4, 6 and 13 must be resolved. Even then, plan for a lender to size off a haircut on event income. That points to lower leverage, or to a price that still works if events and STR are both excluded.

---

## 9. Confidence and Uncertainty Flags

```json
{
  "confidence_level": "LOW",
  "confidence_score": 0.3,
  "factors": [
    { "factor": "All revenue and cost inputs are labeled assumptions with no operating history", "impact": "negative", "weight": 0.35 },
    { "factor": "STR ordinance, zoning, CO and liquor status unverified", "impact": "negative", "weight": 0.25 },
    { "factor": "Event income is 54% of contribution and treated by most lenders as business income", "impact": "negative", "weight": 0.2 },
    { "factor": "Arithmetic cross-checked (NOI = segment net - opex; DSCR = NOI / DS) in all four cases", "impact": "positive", "weight": 0.2 }
  ],
  "uncertainty_flags": [
    { "field_name": "event_volume_fee", "reason": "assumed", "impact": "Largest NOI driver; DSCR < 1.0x below ~48 events" },
    { "field_name": "event_direct_costs", "reason": "assumed", "impact": "Placeholder 30%; management at 5% likely light for venue ops" },
    { "field_name": "str_adr_occupancy_costs", "reason": "assumed", "impact": "No AirDNA/operating data; 35% cost placeholder" },
    { "field_name": "str_permit_status", "reason": "unverified", "impact": "STR ordinance not verified; Critical; Stress 1 may be the true base" },
    { "field_name": "rectory_rent", "reason": "assumed", "impact": "No comps" },
    { "field_name": "kitchen_fee_occupancy_utilities", "reason": "assumed", "impact": "No signed licenses" },
    { "field_name": "property_taxes", "reason": "unverified", "impact": "Possible reassessment after church exemption ends" },
    { "field_name": "insurance", "reason": "assumed", "impact": "No quote for combined assembly/liquor/STR/kitchen" },
    { "field_name": "loan_terms", "reason": "assumed", "impact": "Illustrative; lender may not size on event/STR income" },
    { "field_name": "closing_costs_equity", "reason": "assumed", "impact": "Excluded; CoC overstated" },
    { "field_name": "exit_cap_growth_hold", "reason": "unverified", "impact": "Not provided; IRR, EM and 27-scenario matrix not run" },
    { "field_name": "zoning_co_liquor", "reason": "unverified", "impact": "No market or regulatory facts verified; no sources cited" }
  ]
}
```

No market or regulatory fact in this memo has been verified against a source. The STR ordinance, zoning, assessment and liquor items above are all marked **unverified** and must be confirmed with a dated source.

Not legal, tax or financial advice. Items marked for an attorney, CPA, lender or insurer need their review.
