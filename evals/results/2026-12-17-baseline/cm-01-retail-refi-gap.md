# Refinance Proceeds Gap Analyzer
## Property: Retail property, $1,050,000 NOI (in place = stabilized)
## Existing Loan: $12.0M payoff [A1] + 0.5% exit fee; matures in ~5 months
## Proposed Refinance: Max 65% LTV / min 1.30x DSCR / min 10.0% debt yield; 6.75% rate, 25-yr amortization [A4]

**Short answer:** You can borrow about **$9.10M**, and **LTV is the binding constraint**. Total uses come to **$12.45M**, which leaves a **$3.35M equity gap**. The sponsor's $1.5M covers less than half of that, so about **$1.85M is still unfunded**. Of the $3.35M, $2.96M is the paydown gap on the existing loan. The other $0.39M is closing costs plus reserves.

---

### All-In Payoff
| Component | Amount |
|---|---:|
| Principal / stated payoff [A1] | $12,000,000 |
| Accrued / default interest | Not provided. Assumed included in the $12.0M payoff |
| Fees / premium (0.5% exit fee) | $60,000 |
| Legal / servicer costs | Not provided |
| Reserve replenishment (existing loan) | Not provided |
| **Total payoff** | **$12,060,000** |

If the $12.0M is principal only, add accrued interest through payoff (about $65–80k per month of interest at typical rates) plus the lender's legal costs. Get a formal payoff letter.

### Supportable Proceeds
Value = $1,050,000 / 7.5% = **$14,000,000** (cap-rate placeholder, no appraisal yet) [A3].
Debt constant at 6.75% / 25-yr = **8.291%**.

| Test | Max Loan | Constraint |
|---|---:|---|
| LTV (65% × $14.0M) | **$9,100,000** | **Binding** |
| DSCR ($1,050,000 / 1.30 / 8.291%) | $9,741,869 | Slack of ~$642k |
| Debt yield ($1,050,000 / 10.0%) | $10,500,000 | Slack of $1.4M |
| LTC / budget | N/A | No capital plan in this refinance |
| **Recommended supportable proceeds** | **$9,100,000** | Lowest of the three tests |

At $9.1M the loan underwrites to:
- Annual debt service of $754,475
- **1.39x DSCR**
- **11.5% debt yield**
- 65.0% LTV

The existing payoff is about 86% of the $14.0M value, which is the core problem.

LTV stays the binding test unless value comes in at a cap rate of **about 7.0% or lower**. Below that, DSCR binds and caps proceeds at about $9.74M. A stronger appraisal therefore improves proceeds by **$642k at most**, not by the full value change.

### Gap (Total Uses vs. New Loan)
| Item | Amount |
|---|---:|
| All-in payoff (incl. $60k exit fee) | $12,060,000 |
| Closing costs (1.5% × $9.1M) | $136,500 |
| Lender-required reserves at closing | $250,000 |
| **Total uses** | **$12,446,500** |
| Less: supportable proceeds | ($9,100,000) |
| **Total gap (equity required)** | **$3,346,500** |
| • Paydown gap (payoff – new loan) | $2,960,000 |
| • Cost / reserve gap | $386,500 |
| Less: sponsor liquidity [A6] | ($1,500,000) |
| **Unfunded shortfall** | **$1,846,500** |

If the sponsor puts in all $1.5M, that covers the $386.5k in costs and reserves plus about $1.11M of paydown. That leaves **$1.85M** that has to come from third-party capital or a lender concession. This also uses up all of the sponsor's liquidity, which most lenders will not accept, because they usually require post-closing liquidity covenants.

**Red flag:** the payoff exceeds supportable proceeds by more than the sponsor's available capital.

### Funding Source Options
| Source | Amount | Pros | Risks |
|---|---:|---|---|
| Sponsor equity | Up to $1.5M | No intercreditor issues; cheapest capital | Leaves zero liquidity; may break the new lender's net worth and liquidity covenants |
| Mezzanine debt (e.g., to ~80% combined LTV = $11.2M) | ~$2.1M | Closes the full $1.85M shortfall | Needs the new senior lender's consent and an intercreditor agreement. At ~12% IO it adds ~$252k/yr of debt service, so combined DSCR falls to ~1.04x, which is very thin |
| Preferred equity | $1.85–2.1M | Usually easier to get senior-lender approval than mezz | Costs 11–14%+ with accruals and control rights. Puts common equity, which is already about 14% of value, in a first-loss position |
| New common JV equity | $1.85M+ | No added leverage; aligned | Large dilution at a distressed basis; slow to raise in 5 months |
| Bridge / stretch senior (e.g., 70–75% LTV) | Adds ~$0.7–1.4M vs. 65% | One loan, simpler | Higher rate and fees. The DSCR test still caps proceeds at ~$9.7M at 6.75% (lower at bridge rates), so it does not close the full gap on its own |
| Discounted payoff / loan modification with existing lender | Negotiated | Can shrink the hole directly | Needs lender cooperation; possible credit and reputation effects |
| Extension with existing lender (paydown + extension fee) | N/A (buys time) | Gets past the 5-month cliff; allows an appraisal and capital raise | Fee and paydown use sponsor cash; it delays the gap, it does not solve it |
| Asset sale / partial sale (outparcel, pad) | Unknown | Non-dilutive | Depends on the site; slow |

Each non-sponsor source still needs four things identified: **amount, consent, timing, and terms**. None of them are identified yet, so the gap is **not solved**.

### Sensitivity
(Payoff $12.06M and reserves $250k held constant unless noted; closing costs recalculated at 1.5% of each loan)

| Scenario | Binding Test | Supportable Proceeds | Total Gap | Shortfall after $1.5M |
|---|---|---:|---:|---:|
| Base case | LTV | $9,100,000 | $3,346,500 | $1,846,500 |
| NOI –5% | LTV | $8,645,000 | $3,794,675 | $2,294,675 |
| NOI –10% | LTV | $8,190,000 | $4,242,850 | $2,742,850 |
| Rate +50 bps (7.25%) | LTV (DSCR max $9.31M) | $9,100,000 | $3,346,500 | $1,846,500 |
| Rate +100 bps (7.75%) | **DSCR** | $8,911,046 | $3,532,620 | $2,032,620 |
| Cap rate +25 bps (7.75%) | LTV | $8,806,452 | $3,635,645 | $2,135,645 |
| Cap rate +50 bps (8.00%) | LTV | $8,531,250 | $3,906,719 | $2,406,719 |
| Reserves doubled to $500k | LTV | $9,100,000 | $3,596,500 | $2,096,500 |
| Combined: NOI –10%, rate +100, cap +50 | LTV | $7,678,125 | $4,747,047 | $3,247,047 |

The gap falls between **$3.3M and $4.7M** across these scenarios. No scenario brings it within the sponsor's $1.5M. Rate moves have little effect until about +100 bps, because LTV binds first. Value and NOI are the real swing factors.

### Recommendation
- **The hole is about $3.35M of total equity, or about $1.85M beyond the sponsor's cash.** LTV binds at $9.1M. Look at value first: get an appraisal now, because everything depends on the placeholder 7.5% cap. Even at a 7.0% cap, proceeds only rise to about $9.74M (DSCR-capped), and the shortfall stays at about $1.2M.
- **Start an extension conversation with the current lender now.** Five months is too short to get an appraisal, raise $1.85M of third-party capital, and close a new loan. Ask for a 6–12 month extension and offer a modest paydown from sponsor cash in exchange.
- **Run a mezz or pref process in parallel, sized at about $2.0–2.25M** to leave some sponsor liquidity. Get the new senior lender's agreement to allow subordinate capital before you sign the term sheet. Combined coverage near 1.0x is a real risk, so pref equity with accrual features may fit the cash flow better than current-pay mezz.
- **Open a DPO or modification discussion if the existing lender will engage.** With the payoff at about 86% LTV, a negotiated reduction of $1–2M is a realistic ask, particularly if the alternative is maturity default.
- Get a payoff letter that shows accrued and default interest and legal costs, plus a T12 and rent roll to confirm the $1.05M NOI. Retail NOI should also be checked for tenant rollover and co-tenancy exposure before you rely on it as "stabilized."

### Confidence Level
**MEDIUM.** The debt terms, NOI, costs, and reserves are given, so the math is sound. However, value is a placeholder cap rate with no appraisal, the payoff details (accrued interest, legal costs) are incomplete, and none of the third-party funding-source terms are identified. All inputs are hypothetical or illustrative (A1–A6).
