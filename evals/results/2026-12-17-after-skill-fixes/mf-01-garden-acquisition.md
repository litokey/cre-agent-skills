# Underwriting: 210-Unit Garden Acquisition (Year-1, from Seller T12)
## Generated: 2026-12-17
## Status: MARGINAL. Passes DSCR and debt yield at 65% LTV, but going-in yield on underwritten NOI is thin.

**About the data:** I had the T12 summary totals only: EGI $2,986,740, total opex $1,096,833, NOI $1,889,907, taxes $300,000. I did not have the CSV's line-item or monthly detail. So the line-item benchmark checks (management fee %, payroll, R&M, month-by-month spikes) appear below as items to verify, not as findings. The unit count, price, loan terms, reserves and tax rate are all assumptions (A1 to A5 in the register). None of them is verified.

---

### 1. Year-1 Underwritten NOI

| Line | Seller T12 | Adjustment | Underwritten Y1 | Basis |
|---|---:|---:|---:|---|
| Effective Gross Income | 2,986,740 | 0 | 2,986,740 | T12, accepted as-is (see flags) |
| Property taxes | 300,000 | +56,250 | 356,250 | Reassessment at 1.25% x $28.5M [A5] |
| Replacement reserves | 0 | +63,000 | 63,000 | $300/unit x 210 [A4]; T12 carries none |
| All other opex | 796,833 | 0 | 796,833 | T12; line detail not reviewed |
| **Total opex** | **1,096,833** | **+119,250** | **1,216,083** | |
| **NOI** | **1,889,907** | **-119,250** | **1,770,657** | -6.3% vs seller |

Check: 2,986,740 - 1,216,083 = 1,770,657.

### 2. Loan Sizing (65% LTV)

| Item | Value |
|---|---:|
| Purchase price | $28,500,000 |
| Loan amount (65%) | $18,525,000 |
| Rate / amortization | 6.25% fixed / 30 years, no IO [A3] |
| Monthly payment | $114,062 |
| Annual debt service | $1,368,739 |
| Equity (before closing costs) | $9,975,000 |

### 3. Metrics

| Metric | T12 (as reported) | Underwritten Y1 | Standard threshold | Status (UW) |
|---|---:|---:|---:|---|
| Going-in cap rate | 6.63% | **6.21%** | n/a | Spread to 6.25% debt is about -4 bps (negative leverage) |
| Expense ratio (opex / EGI) | 36.7% | **40.7%** | 35-55% | Good |
| Opex per unit | $5,223 | **$5,791** | $2,000-$12,000 | Within range |
| DSCR | 1.38x | **1.29x** | ≥1.25x | PASS, with little room |
| Debt yield | 10.20% | **9.56%** | ≥9% | PASS |
| Cash-on-cash (pre-closing costs) | 5.22% | **4.03%** | ≥8% (≥5% conditional) | FAIL |
| LTV | 65% | 65% | ≤75% | PASS |
| Price per unit | $135,714 | | $20k-$500k | Within range |

Other figures:
- EGI is about $1,185 per unit per month, which fits the A1 basis for the unit count.
- NOI could fall about 3.4% (about $60,000) before DSCR drops below 1.25x. At 1.25x DSCR the maximum loan is about $19.17M, or about 67% LTV, so 65% is very close to the coverage constraint.
- A 5% NOI miss gives a DSCR of 1.23x.

### 4. Items a Lender or Buyer Would Adjust or Question

1. **No replacement reserves (HIGH).** The T12 shows none. I imputed $63,000 ($300/unit). Lenders typically require $250 to $350 per unit.
2. **Taxes at pre-sale assessment (HIGH).** $300,000 works out to $1,429/unit, or 1.05% of price. A sale-triggered reassessment adds about $56,000 at the assumed 1.25% rate. The jurisdiction is not named, so confirm the actual millage and the reassessment rules.
3. **Management fee: verify (HIGH if missing).** I could not confirm that the T12 includes a market-rate fee. If it is absent or under 3% of EGI:
   - At 3% ($89,602): NOI is $1,681,055, DSCR 1.23x, debt yield 9.07%. DSCR falls below 1.25x.
   - At 5% ($149,337): NOI is $1,621,320, DSCR 1.18x, debt yield 8.75%, cap rate 5.69%.
   **This is the single largest swing item. Confirm it before going further.**
4. **Expense ratio of 36.7% is lean.** It sits at the bottom of the 35-55% range. That often points to understated payroll, R&M, turnover or insurance, or owner-performed services. Check each line against benchmarks (insurance $400-$1,200/unit, R&M $600-$1,500, payroll $800-$2,500, turnover $300-$1,000).
5. **Insurance.** Confirm the premium against a current buyer quote. Carriers have been repricing renewals, and the seller's policy will not carry over.
6. **EGI quality.** Reconcile the T12 revenue to the current rent roll and bank deposits. Look for concessions, bad debt, non-recurring other income, and whether the last 3 months annualized are below the T12. Lenders usually underwrite the lower of T12 and T3 annualized income, with a vacancy floor of at least 5%.
7. **Monthly spikes and cliffs and one-time items.** I could not review these without the monthly data. Normalize any month above 2x or below 0.5x of the category average.

### 5. Verdict

**MARGINAL.** With only the taxes and reserves adjustments, the deal clears the standard lender tests: 1.29x DSCR and 9.56% debt yield. But the underwritten cap rate (6.21%) is below the loan rate (6.25%), so leverage is slightly negative and Year-1 cash-on-cash is about 4%. If the management fee is missing or below market, DSCR drops below 1.25x and the loan would likely be constrained under 65% LTV.

At $28.5M the deal relies on NOI growth. A price that produces a 6.5% cap on underwritten NOI is about $27.2M ($1,770,657 / 0.065). Treat that as a reference point, not a recommendation.

### Confidence: MEDIUM-LOW

```json
{
  "confidence_level": "LOW",
  "confidence_score": 0.45,
  "uncertainty_flags": [
    {"field_name": "unit_count", "reason": "assumed", "impact": "Per-unit metrics and reserves"},
    {"field_name": "purchase_price", "reason": "assumed", "impact": "Cap rate, loan size, tax reassessment"},
    {"field_name": "loan_terms", "reason": "assumed", "impact": "Debt service, DSCR"},
    {"field_name": "reserves", "reason": "estimated", "impact": "NOI -$63,000"},
    {"field_name": "post_sale_taxes", "reason": "assumed", "impact": "NOI -$56,250; jurisdiction unknown"},
    {"field_name": "management_fee", "reason": "unverified", "impact": "Up to -$149k NOI; DSCR could fall to 1.18x"},
    {"field_name": "opex_line_items", "reason": "unverified", "impact": "Only totals reviewed; benchmarks not applied by line"},
    {"field_name": "egi", "reason": "unverified", "impact": "Not reconciled to rent roll or T3"}
  ]
}
```

*Not legal, tax or financial advice. The tax rate, loan terms and insurance need review by a CPA or tax consultant, a lender and an insurer.*
