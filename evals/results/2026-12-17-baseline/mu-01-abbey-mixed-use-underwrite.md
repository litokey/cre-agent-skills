# Underwriting: 9th Street Abbey (1804-1808 S 9th St, St. Louis, MO 63104)
## Generated: 2026-12-17
## Status: MARGINAL. The base case passes, but the income has not been proven yet.

**Bottom line.** On the stated inputs, the property makes **$170,071 NOI**. That is a **9.19% cap rate** on $1.85M and **1.41x DSCR** on a 75% LTV loan. More than half of the income left after direct costs comes from event rentals, about 20% from STR, and every input carries an [A] tag. Neither stress survives intact:

- **Stress 1 (no STR permits):** DSCR drops to **1.26x**, about $600 of NOI above a 1.25x covenant.
- **Stress 2 (events down 40%):** DSCR drops to **0.88x** and cash flow after debt service turns negative.

Only the Rectory and kitchen income is close to contracted, and it does not cover the fixed property costs. Do not count the event or STR income until the permit, agreement and lender items in Section 6 are cleared.

Scope note: this is a Year 1 stabilized underwrite plus the two stresses you asked for. I did not build a 5-year pro forma, an IRR, or the 27-case scenario matrix because no growth, exit or hold inputs were given. Those can come next.

---

## 1. Model Assumptions

| Item | Value | Source |
|---|---|---|
| Purchase price | $1,850,000 | [A8] illustrative |
| Loan | 75% LTV = $1,387,500; 7.25%; 25-yr amortization; no IO | [A8] illustrative, not a quote |
| Monthly / annual debt service | $10,029 / **$120,347** | Calculated |
| Equity (before closing costs) | $462,500 | Calculated |
| Management | 5% of gross segment revenue, allocated to each segment by its revenue | [A7] |
| Fixed property opex | Taxes $28,000; insurance $42,000; common utilities $18,000; R&M $24,000; reserves $15,000 = **$127,000** | [A7] placeholder |
| Reserves | Counted above the NOI line (conservative) | Convention |
| Owner-occupied Rectory unit | $0 revenue | [A] |

---

## 2. Base Case: Revenue and NOI by Segment

"Segment NOI" here means the segment's revenue minus its direct costs and its 5% management share. Shared fixed costs are taken at the property level.

| Segment | Build-up | Gross Revenue | Direct Costs | Mgmt (5%) | Segment NOI | Share of Segment NOI |
|---|---|---:|---:|---:|---:|---:|
| Event hall | 70 events x $3,500; 30% direct | $245,000 | $73,500 | $12,250 | **$159,250** | 53.6% |
| Schoolhouse STR | 3 units x $165 ADR x 365 x 55%; 35% direct | $99,371 | $34,780 | $4,969 | **$59,623** | 20.1% |
| Rectory | 1 LTR unit x $1,400 x 12 x 95%; owner unit $0 | $15,960 | $0 | $798 | **$15,162** | 5.1% |
| Ghost kitchens | 3 x $2,800 x 12 x 85%; utilities $600/occupied station/mo | $85,680 | $18,360 | $4,284 | **$63,036** | 21.2% |
| **Total segments** | | **$446,011** | **$126,640** | **$22,301** | **$297,071** | 100% |
| (-) Fixed property opex | | | | | ($127,000) | |
| **Property NOI** | | | | | **$170,071** | |

### Property-level summary (base)

| Metric | Value | Threshold (skill default) | Status |
|---|---:|---:|---|
| Gross revenue | $446,011 | | |
| Total opex (direct + mgmt + fixed) | $275,940 (61.9% of revenue) | 35-55% | FLAG: high because event, STR and kitchen costs are grossed up into opex. Normal for an operating-business mix, but it means more operating leverage |
| **NOI** | **$170,071** | | |
| **Cap rate on price** | **9.19%** | | |
| **DSCR (75% LTV)** | **1.41x** | >= 1.25x | PASS |
| Debt yield | 12.26% | >= 9% | PASS |
| Cash flow after debt service | $49,723 | | |
| Cash-on-cash (pre-closing costs) | 10.75% | >= 8% | PASS |
| LTV | 75% | <= 75% | PASS |
| Max loan at 1.25x DSCR, same terms | $1,568,614 | | DSCR does not limit the loan here; LTV does |

---

## 3. Stress Cases

| | Base | Stress 1: STR to LTR | Stress 2: Events -40% | Combined (both) |
|---|---:|---:|---:|---:|
| Event hall segment NOI | $159,250 | $159,250 | $95,550 | $95,550 |
| Schoolhouse segment NOI | $59,623 (STR) | $40,612 (LTR) | $59,623 | $40,612 |
| Rectory segment NOI | $15,162 | $15,162 | $15,162 | $15,162 |
| Ghost kitchen segment NOI | $63,036 | $63,036 | $63,036 | $63,036 |
| Gross revenue | $446,011 | $389,390 | $348,011 | $291,390 |
| Management (5%) | $22,301 | $19,470 | $17,401 | $14,570 |
| Fixed opex | $127,000 | $127,000 | $127,000 | $127,000 |
| **Property NOI** | **$170,071** | **$151,060** | **$106,371** | **$87,360** |
| NOI change vs. base | | -$19,011 (-11.2%) | -$63,700 (-37.5%) | -$82,711 (-48.6%) |
| **Cap rate on price** | **9.19%** | **8.17%** | **5.75%** | **4.72%** |
| **DSCR** | **1.41x** | **1.26x** | **0.88x** | **0.73x** |
| Debt yield | 12.26% | 10.89% | 7.67% | 6.30% |
| Cash flow after DS | $49,723 | $30,713 | **($13,977)** | **($32,987)** |
| Cash-on-cash | 10.75% | 6.64% | -3.02% | -7.13% |
| Max loan at 1.25x DSCR | $1,568,614 | $1,393,277 | $981,090 | $805,752 |

Notes on how each stress was built:

- **Stress 1:** 3 units x $1,250 x 12 x 95% = $42,750 revenue, with no STR direct costs and management held at 5%. The NOI loss is only $19k because the $34.8k of STR direct costs also goes away. DSCR is **1.26x, which leaves $626 of NOI above 1.25x**. That is no cushion: one bad expense line breaks the covenant.
- **Stress 2:** Event revenue falls to $147,000 (42 events at $3,500) and direct costs fall to $44,100. Each $1 of lost event revenue costs about $0.65 of NOI after direct costs and management. The deal **fails 1.0x** and the CRITICAL dealbreaker applies: DSCR is close to the 0.80x red line, and the combined case is below it at 0.73x.
- **Combined:** I added this case because the two risks can occur together; it was not requested. It is a CRITICAL dealbreaker, with DSCR of 0.73x, below 0.80x.

### Breakevens

| Test | STR in place | Schoolhouse as LTR |
|---|---|---|
| Event revenue decline that brings DSCR to 1.25x | -12.3% (about 61 events) | -0.4% (essentially none) |
| Event revenue decline that brings DSCR to 1.00x | -31.2% (about 48 events) | -19.3% (about 56 events) |
| Each +$10,000 of property tax | -0.08x DSCR | -0.08x DSCR |

### "Lender core" view

If a lender counts only the near-contracted income (the Rectory LTR unit and the kitchen licenses), segment NOI is $78,198. That is **$48,802 short of the $127,000 of fixed property costs**, before any debt service. The deal can only be financed if events and STR (or LTR) income are counted, so how the lender treats that income is a gating question.

---

## 4. Key Sensitivities (in order of impact)

1. **Event volume and fee (A1).** This is 54% of segment NOI. A 40% decline cuts NOI by 37.5%, and no booking history has been provided.
2. **STR permit status (A3).** It is a binary risk worth about $19k of NOI. Losing it uses up all DSCR cushion above 1.25x.
3. **Property tax reassessment (A7).** If the parcel was exempt under church ownership, the $28,000 placeholder may be far too low once it goes on the rolls. Each $10k costs 0.08x DSCR.
4. **Insurance (A7).** $42,000 covers event and liquor liability. Markets for this coverage are thin, so the quote may come in higher, and the policy may exclude some uses (STR, assembly).
5. **Kitchen occupancy and utility pass-through (A6).** Landlord-paid utilities take 21% of kitchen revenue, and nothing is metered or signed.

---

## 5. Specialty Use Review: Arrangement Map

| Space | Use | Agreement form | Lease or license (attorney to confirm) | Permit status | Source / date |
|---|---|---|---|---|---|
| Former church | Event venue (assembly) | Not provided; facility use / rental agreement expected | Likely a license or facility use agreement | Unknown: assembly occupancy, posted capacity, liquor arrangement | None provided |
| Schoolhouse (3 units) | STR | Not provided; booking terms / platform terms | Transient occupancy, not a lease | Unknown: City STR registration or permit status, any cap or zoning limit | None provided |
| Rectory unit 1 | Owner-occupied | None | Owner use | N/A, but lender owner-occupancy rules apply | None provided |
| Rectory unit 2 | Long-term residential | Not provided | Lease (Missouri landlord-tenant law) | Residential occupancy / rental registration, if the City requires it | None provided |
| Kitchen building (3 stations) | Shared / ghost kitchen | Not provided; inputs say "licensed" | Likely a license; substance controls, so attorney to confirm | Unknown: who holds the food permit, hood / suppression / grease trap approvals | None provided |

Because there are no agreements, permits or operating history, **every stream is currently unpapered and unproven**. Under the skill rules, that sets confidence to LOW and means underwriting should be shown with and without each stream, which Section 3 does.

### Income characterization

| Stream | Contracted or transactional | Basis | Lender view (to confirm) | Assumptions |
|---|---|---|---|---|
| Event fees | Transactional, likely seasonal | 70 x $3,500 net | Probably business income; may be excluded or heavily haircut | A1, A2 |
| STR | Transactional, seasonal | ADR x occupancy | Often haircut or excluded; some lenders require 12-24 months of history | A3, A4 |
| Rectory LTR | Contracted (12-month lease) | $1,400/mo | Real estate rent | A5 |
| Kitchen licenses | Contracted if term licenses are signed; transactional if month-to-month | $2,800/mo x 85% | Could be treated as rent or as business income, depending on the form | A6 |

---

## 6. What Must Be Confirmed Before This Income Is Counted

| # | Item to confirm | Why it matters | Who confirms | Severity |
|---|---|---|---|---|
| 1 | **STR legality for this parcel:** current City of St. Louis STR registration or permit rules, any zoning limits on STR in this district, whether permits are being issued, and whether the parcel holds or can get one | Decides whether $59.6k of segment NOI exists. If not, Stress 1 is the base case | Land use / zoning attorney; City of St. Louis permitting and zoning staff (get the answer in writing, with a date) | CRITICAL |
| 2 | **Assembly use for the church:** zoning allows event / assembly use; certificate of occupancy for assembly; posted occupant load; fire alarm / sprinkler / egress compliance | Without assembly approval, the event income (54% of NOI) cannot legally be earned | City Building Division and Fire Marshal; zoning attorney; MEP / fire-protection engineer | CRITICAL |
| 3 | **Liquor structure:** whether the venue holds a license, relies on caterers' licenses, or uses temporary event permits; and whether the license transfers to a new owner | Drives the event business model, insurance and liability exposure | Liquor counsel; City excise / licensing office and Missouri state liquor control | HIGH |
| 4 | **Event booking history:** 24-36 months of bookings, average net fee, cancellations, deposits held, forward book, seasonality | A1 is unsupported. Breakeven to 1.0x DSCR is only a 31% decline | Seller (produce records); buyer's analyst / accountant (tie to bank deposits and tax returns) | CRITICAL |
| 5 | **Event agreement form:** rental period, capacity, deposits, cancellation, two-way indemnity, event and liquor liability with owner as additional insured, vendor rules, noise / end time | The stream is unpapered, and the owner carries the liability | Real estate / hospitality attorney | HIGH |
| 6 | **Kitchen licenses:** signed agreements, term, fee, who holds each food / health permit, maintenance split (hood, grease trap, pests), equipment ownership, removal remedy, and whether utilities can be sub-metered or passed through | A6 is unsigned. Landlord-paid utilities take $18.4k. If the brands operate under the owner's permit without agreements, that is a red flag | Attorney (lease vs. license); City Health Department (food permits); fire marshal (hood / suppression); utility consultant (metering) | HIGH |
| 7 | **Property tax status and reassessment:** whether the parcel(s) were exempt as religious use; the post-sale assessed value; any special assessments; whether there is any abatement or TIF that restricts use | The $28,000 placeholder may be badly understated | City Assessor / Collector records; tax counsel or a property tax consultant; title company (tax certificate) | HIGH |
| 8 | **Insurance:** a bound quote that covers assembly, liquor liability, STR, commercial kitchen and residential under one program, with no use exclusions | The $42,000 is a placeholder, and a coverage gap could stop the event or STR use | Insurance broker / underwriter | HIGH |
| 9 | **Lender treatment of income:** which streams count toward DSCR, any haircuts, history requirements, and how the owner-occupied unit affects loan eligibility or product | The skeleton loan only works if event and STR / LTR income is counted (the core view is -$48.8k before debt) | Lender / mortgage broker (term sheet in writing) | CRITICAL |
| 10 | **Owner-occupied Rectory unit:** separate access and utilities; tax classification; lender owner-occupancy rules; confirm $0 rent is underwritten (it is here) | Owner use must not be counted as rental income | Lender; CPA; attorney | MEDIUM |
| 11 | **Use conflicts:** late-night events next to STR guests and LTR tenants; kitchen delivery traffic and loading; parking for assembly use | Could trigger complaints, enforcement or permit conditions | Zoning attorney; property manager; City zoning staff | MEDIUM |
| 12 | **Title / zoning / code:** title commitment and survey (multiple addresses, so confirm all parcels and contiguity), any deed restrictions from the church conveyance, open code violations, historic-district or landmark review requirements, and conforming status of each use | Restrictions from a religious grantor, or a nonconforming use, can bar event or STR use. Lis pendens or bankruptcy would be dealbreakers | Title company and real estate attorney; ALTA surveyor; City Building Division; historic preservation staff if the site is in a local historic district | HIGH |
| 13 | **Rents and STR performance:** comps for the $1,400 Rectory unit and the $1,250 Schoolhouse LTR; STR comps (ADR, occupancy) for nearby units | A3, A5 and A9 are unsupported | Broker opinion / appraiser; STR data provider; local property manager | MEDIUM |
| 14 | **Business vs. real estate income for tax and entity structure:** whether events and kitchens should sit in a separate operating company, and sales / lodging tax collection on STR and events | Affects liability, tax and how lenders treat the income | CPA; attorney | MEDIUM |

None of these facts were verified for this memo, and no permit, ordinance or record was checked. St. Louis STR and zoning rules change and can be challenged in court, so record the source and date of every answer.

---

## 7. Quality Checks

- NOI = revenue - opex in every case: Base $446,011 - $275,940 = $170,071. Stress 1 $389,390 - $238,330 = $151,060. Stress 2 $348,011 - $241,640 = $106,371. Combined $291,390 - $204,030 = $87,360. All tie.
- DSCR = NOI / $120,347 in every case. Ties.
- Price per unit is not meaningful for this mixed-use campus, so that check was skipped.
- Opex ratio of 61.9% is outside the 35-55% band. That is because direct operating costs are grossed up; I flagged it rather than adjusting it.
- No seller NOI was provided, so there is no variance check against it.
- DSCR < 1.0x in Stress 2 and the combined case is flagged CRITICAL. The combined case is below 0.80x.

## 8. Confidence

```json
{
  "confidence_level": "LOW",
  "confidence_score": 0.3,
  "factors": [
    { "factor": "Arithmetic fully reconciled; stresses and breakevens computed", "impact": "positive", "weight": 0.2 },
    { "factor": "Every income and expense input is an assumption [A1-A9]; no booking history, STR data, signed licenses or leases", "impact": "negative", "weight": 0.35 },
    { "factor": "Permit status unknown for STR, assembly, liquor and food uses", "impact": "negative", "weight": 0.25 },
    { "factor": "Possible tax reassessment from former exempt church use", "impact": "negative", "weight": 0.1 },
    { "factor": "Lender treatment of business-type income unconfirmed", "impact": "negative", "weight": 0.1 }
  ],
  "uncertainty_flags": [
    { "field": "event_revenue", "reason": "assumed (A1, A2); no booking history", "confidence": "LOW" },
    { "field": "str_revenue", "reason": "assumed (A3, A4); permit status unknown", "confidence": "LOW" },
    { "field": "rectory_rent", "reason": "assumed (A5); no comps", "confidence": "MEDIUM" },
    { "field": "kitchen_revenue_and_utilities", "reason": "assumed (A6); no signed licenses", "confidence": "LOW" },
    { "field": "property_taxes", "reason": "placeholder (A7); possible reassessment from exempt status", "confidence": "LOW" },
    { "field": "insurance", "reason": "placeholder (A7); no bound quote for assembly / liquor / STR", "confidence": "LOW" },
    { "field": "loan_terms", "reason": "illustrative (A8), not a quote; income eligibility unconfirmed", "confidence": "LOW" },
    { "field": "stress_inputs", "reason": "illustrative (A9)", "confidence": "MEDIUM" }
  ]
}
```

## 9. Verdict

**MARGINAL. Do not count the event and STR income until it is confirmed.** On paper, the base case works: 9.19% cap rate, 1.41x DSCR and 12.3% debt yield. However, 74% of segment NOI comes from two transactional streams with no permits, agreements or history in the file.

- If STR is unavailable, the deal is at the edge of 1.25x (1.26x).
- If events come in 40% light, it does not cover debt service (0.88x).
- If both happen, it is below the 0.80x dealbreaker line.

Before going firm, I recommend:

1. Get written answers on items 1, 2, 4 and 9 in Section 6.
2. Underwrite to Stress 1 (the Schoolhouse as LTR) as the base until an STR permit is in hand.
3. Size the loan or the price so that a roughly 30% event shortfall still clears 1.0x. With STR off, that means reducing debt or price, or getting more equity, by about $200k of loan (to roughly $1.19M).
