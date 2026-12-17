# Industrial Underwriting Model
## Property: 120,000 SF bulk warehouse (1998, 28' clear), single-tenant 3PL
## Status: FAIL at $14.5M with 60% LTV as structured (MARGINAL closer to ~$13.3–13.7M)

**Short answer:** In-place NOI is **$843,300**, a **5.82% cap rate**, at **$120.83/SF**. A 60% loan ($8.7M at 6.50% on a 25-year amortization) costs $704,916/yr, so it covers debt service only **1.20x** and the debt yield is **9.7%**. The 8.10% loan constant is well above the 5.82% cap rate, so leverage hurts returns from day one. The lease runs out in month 26 with no renewal option. If the tenant leaves, re-leasing costs about **$871K in cash** (TI, LC, and carrying the empty building) and about **$1.56M in total economic cost** (about $13/SF, or 10.7% of the price) once lost rent is counted. That lands in Year 3, when the property brings in almost no income. Lenders will not treat this as a stabilized 60% loan. They will look at the building as if it were empty, size the loan to the lower of 1.25x coverage or a 9–10% debt yield, and require reserves for the rollover. In practice that means **roughly 46–57% leverage plus an upfront reserve**, or a bank/bridge loan priced for transitional risk.

---

### Base Assumptions
| Item | Value | Source |
|---|---|---|
| Subtype | Bulk distribution, 120,000 SF, 28' clear, 1998 | Given (A1) |
| Lease | NNN, $7.25/SF, 2.5% bumps, 26 months left, no option | Given (A2) |
| Non-recoverables | Reserves $0.15/SF; 1% of rent mgmt fee | Given (A3) |
| Price / Debt | $14.5M; 60% LTV, 6.50%, 25-yr amort | Given (A4) |
| Rollover market | $8.50 NNN, 9 mo downtime, TI $3.00, LC 6% of 5-yr rent, carry $2.10/SF/yr | Given, broker view (A5) |
| Hold period | 5 years | **My assumption (A6)**, not provided |
| Exit cap | 6.25% on Year 6 NOI | **My assumption (A7)**: 1998 vintage, 28' clear is below modern 32'–36' spec, building is ~33 years old at exit |
| Closing / sale costs | 1.5% / 2.0% | **My assumption (A8)** |
| Rent timing | "Current year" = closing months 1–12; bumps at months 13 and 25 | **My assumption (A9)** |
| New lease | Starts month 36 at $8.50 flat (no market growth before signing), 5-yr term, 2.5% bumps, no free rent | **My assumption (A10)** |
| LC base | 6% × 5-yr rent with bumps ($5.36M) = $321,687 (flat-rent basis would be $306,000) | Calculation choice |

### In-Place Cash Flow (Year 1)
| Line | $/yr | $/SF |
|---|---|---|
| Base rent (contractual) | $870,000 | $7.25 |
| Reimbursements | Pass-through (NNN); nets to zero | n/a |
| Less: mgmt fee not recoverable (1%) | ($8,700) | ($0.07) |
| Less: reserves | ($18,000) | ($0.15) |
| **NOI** | **$843,300** | **$7.03** |

| Metric | Value |
|---|---|
| Going-in cap rate | **5.82%** |
| Price / SF | **$120.83** |
| Loan (60% LTV) | $8,700,000 |
| Annual debt service (6.50%, 25-yr) | $704,916 ($58,743/mo), constant 8.10% |
| DSCR (in-place) | **1.20x** |
| Debt yield | **9.69%** |
| Year 1 cash flow after debt service | $138,384 (2.3% cash-on-cash on $6.02M equity incl. closing) |

Contractual income vs. market assumption: Years 1–2 and months 25–26 are contractual. Everything from month 27 on depends on market assumptions.

### Lease Risk
- **WALT:** 2.17 years (26 months). 100% of rent and 100% of SF expire at the same time.
- **Major rollover year:** Year 3 (month 26). The in-place rent at expiry is $7.62/SF.
- **Concentration:** One tenant at 100%. A private 3PL that is unrated and has provided no financials.
- **Options:** None. Renewal depends entirely on negotiation, and for a 3PL it usually depends on whether *their* customer contract renews.

### Release Assumptions and What Rollover Costs Us (tenant leaves case)
| Cost item | Calculation | Amount | $/SF |
|---|---|---|---|
| Lost rent during downtime | $7.62 × 120,000 × 9/12 | $685,533 | $5.71 |
| Vacant carry (taxes, insurance, CAM) | $2.10 × 120,000 × 9/12 | $189,000 | $1.58 |
| TI | $3.00 × 120,000 | $360,000 | $3.00 |
| LC | 6% × $5.36M five-year rent | $321,687 | $2.68 |
| **Cash out of pocket (carry + TI + LC)** | | **$870,687** | **$7.26** |
| **Total economic cost (incl. lost rent)** | | **$1,556,220** | **$12.97** |
| Debt service still due during the 9 dark months | | $528,687 | not covered by property income |

- **Market rent view:** $8.50 vs. $7.62 at expiry is an **11.6% mark-to-market**, or +$105,956/yr. Recovering the $1.56M economic cost from that increase takes about **14.7 years**. The rent increase does not pay for the rollover within any normal hold period.
- **Spec / reconfiguration:** A 120K SF bulk box with 28' clear can be leased to a broad pool of tenants. It is not specialized. But it will compete against newer 32'+ product, so the 9-month downtime and the $8.50 rent are a broker's view, not dated comps (A5). Facts still needed: dock door count and ratio, truck court depth, trailer parking, sprinkler type (ESFR or not), and power.

**Year 3 cash crunch (levered):** NOI $27,967 − debt service $704,916 − TI/LC $681,687 = **−$1,358,636**. That is a capital call equal to about 23% of the initial equity. Total equity at risk is about **$7.38M**.

### Annual Cash Flow (base case: tenant vacates)
| Year | 1 | 2 | 3 | 4 | 5 | 6 (exit NOI) |
|---|---|---|---|---|---|---|
| Rent | $870,000 | $891,750 | $237,341 | $1,022,125 | $1,047,678 | $1,073,870 |
| NOI | $843,300 | $864,832 | $27,967 | $993,904 | $1,019,201 | $1,045,131 |
| TI/LC | – | – | ($681,687) | – | – | |
| DSCR | 1.20x | 1.23x | 0.04x | 1.41x | 1.45x | |
| Levered CF | $138,384 | $159,916 | ($1,358,636) | $288,987 | $8,823,037* | |

*Includes net sale proceeds: $16.72M gross at 6.25%, less 2% costs, less the $7.88M loan balance.

### Capital Plan
- **Immediate repairs:** Not provided. No PCA was supplied.
- **Near-term replacements:** Not provided. This is a 1998 building, so the roof, paving, and HVAC are likely at or near the end of their useful lives. Under many NNN leases, roof and structure stay with the landlord. **The $0.15/SF reserve is the only capital in the model.** A roof replacement alone could cost more than the entire Year 1 cash flow. This is the biggest gap in the model.
- **Competitiveness upgrades:** Possibly LED lighting, dock equipment, and ESFR. Not quantified. Get a PCA before you rely on the $8.50 rent.
- **Rollover capital:** TI/LC of $681,687 in Year 3, as above.

### Returns Summary
| Metric | Base (vacate, 9 mo) | Renewal sensitivity† | Downside: 15 mo downtime | Downside: 12 mo, $8.00 rent, 6.75% exit |
|---|---|---|---|---|
| Going-in yield | 5.82% | 5.82% | 5.82% | 5.82% |
| Stabilized yield on cost‡ | 6.38% | n/a | lower | lower |
| Unlevered IRR | **6.1%** | 8.3% | 5.1% | 2.9% |
| Levered IRR (60% LTV) | **5.8%** | 10.5% | 3.4% | −1.9% |
| Equity multiple | **1.34x** | 1.62x | 1.20x | 0.90x |

†Renewal sensitivity: tenant renews at $8.50 with no downtime, $1.00 TI, and 3% LC. These are my assumptions, not broker inputs.
‡Year 4 NOI $993,904 ÷ (price + closing + TI/LC + vacant carry ≈ $15.59M).

**Exit cap sensitivity (base case):** 6.00% → 6.9% unlevered / 7.5% levered; 6.50% → 5.4% / 4.1%; 7.00% → 4.0% / 0.9%.

In the base case the levered IRR (5.8%) is *below* the unlevered IRR (6.1%), because debt at 6.50% costs more than the asset earns. Debt reduces returns here.

**Price check (base case, same assumptions):** About **$13.7M** gets to a 7.5% unlevered IRR, **$13.4M** to 8.0%, and **$13.3M** to a 10% levered IRR. At 60% LTV, an in-place DSCR of 1.25x needs a loan of about $8.33M or less, which implies a price of about $13.9M.

---

# Industrial Tenant Credit Analysis
## Status: PARTIAL (no tenant financials, guaranty, or parent information)

| Tenant | SF | Rent Share | Remaining Term | Credit Visibility | Key Risk |
|---|---|---|---|---|---|
| Private 3PL (unnamed) | 120,000 (100%) | 100% | 26 mo, no option | None: unrated, no financials, guaranty unknown | Leaving at expiry; 3PL occupancy follows its customer contracts |

- **Tenant credit risk: HIGH.** There is nothing to underwrite. A 3PL's stay usually depends on a contract with an end customer that may be shorter than the lease. These businesses are cyclical with freight and retail volumes, and margins are thin.
- **Lease durability: HIGH risk.** 26 months is under the term of almost any permanent loan, and there is no option.
- **Replacement risk: MODERATE.** The building is generic bulk distribution with a broad user pool, but it is older (28' clear, 1998) and competes with newer product.
- **Asset-level view:** The asset is only as durable as the next 26 months of rent plus the market's appetite for a 1998, 28' box. Credit risk and release risk are both elevated. Release risk is the one you can actually underwrite.
- **Downside:** If the tenant leaves, plan for 9–15 months dark, about $680K of TI/LC, about $250–270K/yr of carry plus reserves, and debt service with no income behind it. If the tenant defaults *before* expiry, the cost moves earlier and recovery on a private tenant is uncertain.
- **Diligence requests:** Tenant financials, any parent or guarantor, the tenant's underlying customer contract and its term, renewal discussions (a signed LOI or an early extension would change this deal), the tenant's own investment in the site (racking, automation), an estoppel, and payment history.

---

# Industrial Financing Fit: How Lenders Will Treat the Rollover
## Status: COMPLETE (directional; no lender quotes)

**Deal classification:** Near-roll, single-tenant. Not stabilized for permanent-debt purposes.

**How lenders will size it** (sizing haircuts are my illustrative assumptions: 10% vacancy, 3% mgmt, $0.50/SF TI/LC reserve):

| Underwriting lens | NOI | DSCR at $8.7M | Debt yield | Max loan at 1.25x | Max loan at 9–10% DY |
|---|---|---|---|---|---|
| In-place, as presented | $843,300 | 1.20x | 9.7% | $8.33M (57%) | $8.4–9.4M |
| Lender-adjusted, in-place rent | $681,510 | 0.97x | 7.8% | $6.73M (46%) | $6.8–7.6M (47–52%) |
| Lender-adjusted, $8.50 market rent | $812,460 | 1.15x | 9.3% | $8.02M (55%) | $8.1–9.0M |

- **Value without the tenant:** The appraiser will likely deduct lease-up costs from stabilized value. At a 6.25% cap that gives about $14.2M ($8.7M = 61% LTV). At 6.75% it gives about $13.1M ($8.7M = 67% LTV). Either way, 60% of the purchase price is more than 60% of the value lenders will underwrite.
- **Structure lenders will require:** an upfront TI/LC and carry reserve (about $0.7–0.9M, sized to the $870K cash cost), and/or a cash flow sweep starting 12–18 months before expiry. A sweep alone does not cover it: excess cash in the year before expiry is only about $160K. Lenders may also ask for recourse or a carve-out guaranty, and an extension or re-leasing covenant.

| Lender Type | Fit | Why It Fits | Key Concern |
|---|---|---|---|
| Bank | **MODERATE–STRONG (first call)** | Comfortable with 3–5 yr terms, recourse, and holdbacks for rollover | Will likely cap leverage at ~50–55% and require a TI/LC reserve; wants sponsor liquidity to cover the dark period |
| Life Company | LOW | — | Single-tenant with 26 months left, private unrated tenant, 1998 vintage; outside their stabilized focus |
| CMBS | LOW–MODERATE | Non-recourse; can be structured | Single-tenant lease expires early in the loan term, so expect a cash trap, a large upfront reserve, and dark-value sizing; may fail 1.25x and debt yield tests |
| Bridge / Debt Fund | MODERATE | Built for near-roll deals; can fund TI/LC in the future | Higher cost and floating rate on an asset already showing negative leverage; makes the return problem worse |
| SBA 504 | NOT APPLICABLE | Investor acquisition, not an owner-user | — |

**Recommended path:** (1) Before committing, try to get a tenant extension or an LOI as a closing condition or price contingency. A signed 5+ year renewal moves the deal to life company or CMBS fit and adds roughly 4–5 points of levered IRR. (2) If there is no extension, use bank debt at about 50–55% LTV with a funded rollover reserve. (3) Re-price toward about $13.3–13.7M to reflect the rollover cost and negative leverage.

---

### Key Risks
1. Single-tenant expiry in 26 months, with no option and no visibility into the tenant's credit.
2. Negative leverage: the 8.10% loan constant is above the 5.82% cap rate, and 1.20x in-place DSCR is below typical 1.25x minimums.
3. A $1.36M levered shortfall in Year 3, or $1.46M with 15 months of downtime.
4. Building capital for a 1998 building (roof, paving, HVAC) is not underwritten beyond the $0.15/SF reserve.
5. The release assumptions are a broker view without dated comps. With 12 months of downtime and $8.00 rent, the equity multiple falls below 1.0x.
6. The IRR depends heavily on the assumed 6.25% exit cap. Each 50 bps adds or removes about 1.4 points of unlevered IRR.

### Verdict
**FAIL at $14.5M / 60% LTV as structured.** The base case depends on **re-tenanting successfully**, not on durable in-place income. It produces a 6.1% unlevered and 5.8% levered IRR, a 1.34x equity multiple, a 1.20x DSCR, and a Year 3 capital call. It becomes **MARGINAL** at about $13.3–13.7M with a funded rollover reserve, and could pass if the tenant signs a long-term extension before closing.

### Confidence Level
**MEDIUM** for the in-place math and rollover cost arithmetic. All key inputs were provided, but the release costs are broker estimates.
**LOW** for the return conclusions and tenant credit. There is no tenant financial information, no PCA or capital plan for a 1998 building, and the exit cap, hold period, and transaction costs are my assumptions (A6–A10).
