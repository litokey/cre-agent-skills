# Underwriting: 210-Unit Garden Acquisition (Year-1 Underwritten NOI and Loan Sizing)
## Generated: 2026-12-17
## Status: MARGINAL. The debt metrics pass with little room; levered cash yield is thin.

**Scope.** This is a Year-1 underwrite and loan sizing, as you asked. It is not a full 5-year pro forma, because there is no exit cap, rent growth, hold period or CapEx plan to project with. I worked from the T12 totals in the task inputs: EGI $2,986,740, OpEx $1,096,833, NOI $1,889,907, taxes $300,000. The only line item I had was taxes, so I could not check the other expense categories one by one. Those items are listed as verification flags in Section 5. They are not adjustments.

---

## 1. Underwritten Year-1 NOI

| Line | Seller T12 | Adjustment | Underwritten Y1 | Basis |
|---|---:|---:|---:|---|
| Effective Gross Income | $2,986,740 | $0 | $2,986,740 | Kept at T12. See flags on vacancy, concessions and other income |
| Property Taxes | $300,000 | +$56,250 | $356,250 | Reassessed on sale at 1.25% x $28.5M [A5] |
| Replacement Reserves | $0 | +$63,000 | $63,000 | $300/unit x 210 [A4]. T12 carries none |
| All other OpEx | $796,833 | $0 | $796,833 | Kept at T12, pending line-item review |
| **Total OpEx** | **$1,096,833** | **+$119,250** | **$1,216,083** | |
| **NOI** | **$1,889,907** | **-$119,250** | **$1,770,657** | **6.3% below seller** |

The check holds: $2,986,740 - $1,216,083 = $1,770,657. The variance from the seller's NOI is -6.3%, which is inside the skill's 15% tolerance.

## 2. Loan Sizing (65% LTV, 6.25%, 30-yr amortization)

| Item | Amount |
|---|---:|
| Purchase price | $28,500,000 ($135,714/unit) |
| Loan (65% LTV) | $18,525,000 |
| Equity, before closing costs | $9,975,000 |
| Monthly P&I | $114,062 |
| Annual debt service | $1,368,739 |
| Loan balance at end of Year 5 (for reference) | $17,290,724 |

**What the underwritten NOI could support:**

| Sizing constraint | Max loan | vs. $18.525M requested |
|---|---:|---|
| 1.25x DSCR | $19,171,756 (67.3% LTV) | Requested loan fits, with about $647K of headroom |
| 1.30x DSCR | $18,434,381 (64.7% LTV) | A 1.30x lender would cut the loan by about $91K |
| 9.0% debt yield | $19,673,967 | Fits |

At 65% LTV, leverage is the binding constraint, but DSCR is close behind. If the lender's DSCR floor is 1.30x or higher, the loan will be cut slightly.

## 3. Metrics

| Metric | Seller T12 | Underwritten Y1 | Threshold (skill default) | Status (UW) |
|---|---:|---:|---:|---|
| Going-in cap rate | **6.63%** | **6.21%** | No exit cap given, so spread cannot be tested | n/a |
| Expense ratio (OpEx / EGI) | 36.7% | **40.7%** | 35–55% range | PASS |
| OpEx per unit | $5,223 | **$5,791** | $2,000–$12,000 | PASS |
| NOI per unit | $9,000 | $8,432 | n/a | n/a |
| DSCR | 1.38x | **1.29x** | ≥ 1.25x | PASS, but MARGINAL (within 10%) |
| Debt yield | 10.20% | **9.56%** | ≥ 9.0% | PASS, but MARGINAL (within 10%) |
| Cash-on-cash (pre-closing costs) | 5.2% | **4.0%** | ≥ 8% pass / ≥ 5% conditional | **FAIL** |
| LTV | 65% | 65% | ≤ 75% | PASS |

Cash-on-cash uses equity before closing costs. Once acquisition costs are included it will be lower still.

The underwritten cap rate is 6.21%, against a 6.25% loan rate, so leverage is roughly neutral to slightly negative. That is why cash-on-cash is only 4.0% at 65% LTV. Returns have to come from NOI growth, not from leverage.

## 4. Sensitivity: Management Fee

I could not confirm that the T12 includes a management fee. If it does not, imputing one at market moves the deal as follows:

| Scenario | NOI | Cap rate | DSCR | Debt yield | Expense ratio |
|---|---:|---:|---:|---:|---:|
| Underwritten (above) | $1,770,657 | 6.21% | 1.29x | 9.56% | 40.7% |
| + 3% mgmt fee ($89,602) | $1,681,055 | 5.90% | 1.23x | 9.07% | 43.7% |
| + 5% mgmt fee ($149,337) | $1,621,320 | 5.69% | **1.18x** | **8.75%** | 45.7% |

At a 5% fee, both DSCR and debt yield fall below the default thresholds, and the loan would have to be sized down to roughly $17.3M at 1.25x. **Confirming the management fee is the single most important check in this underwrite.**

## 5. T12 Items a Lender or Buyer Would Adjust

**Adjusted in this underwrite**
1. **Property taxes (HIGH).** The T12 shows $300,000, about 1.05% of price. A sale reassessment at 1.25% of price adds $56,250. The real rate depends on the jurisdiction, which is not named, so confirm the millage and reassessment rules.
2. **No replacement reserves (HIGH).** Lenders always underwrite reserves. $300/unit adds $63,000. A lender may require $250–$450/unit depending on the property's condition report.

**Need verification against the T12 line items before final terms**
3. **Management fee.** Check that it exists and is at least 3% of EGI. Lenders typically underwrite the greater of the actual fee or 3–5%. If the property is owner-managed with no fee, this is a HIGH-severity adjustment (see Section 4).
4. **Vacancy and credit loss.** Lenders apply the greater of actual vacancy or a market floor, typically 5–7%. If T12 economic vacancy is below that floor, EGI comes down.
5. **Concessions and bad debt.** Check whether they are netted in the T12 and whether any concessions are still running. Burning-off concessions inflate trailing income relative to forward income.
6. **Other income.** Check for one-time items such as insurance proceeds, lease-termination fees or deposit forfeitures. Lenders usually take trailing 12 or a 3-month annualized figure, whichever is lower.
7. **Insurance.** Re-quote at buyer's coverage. Seller policies often reflect older or blanket pricing, and the market has been hardening.
8. **Payroll, R&M and turnover.** Look for months below 50% of the category average, or for missing turnover costs. Both are signs of deferred spend. Also check whether CapEx items have been expensed, or the reverse.
9. **Utilities.** Confirm which utilities the owner pays and whether RUBS income is grossed up in other income.
10. **Revenue trend.** Lenders give more weight to trailing 3 months than trailing 12 when rents or occupancy are moving.

## 6. Base Case Verdict

**MARGINAL.** At the $28.5M ask, the underwritten going-in cap rate is 6.21%. A 65% loan works at 1.29x DSCR and 9.56% debt yield, but both are within 10% of standard thresholds. Cash-on-cash is 4.0%, which fails, and leverage is roughly neutral because the cap rate is close to the 6.25% loan rate. If the T12 does not already carry a market management fee, DSCR falls to about 1.18–1.23x and the loan would need to be resized. No dealbreaker applies: DSCR is well above 0.80x in every case tested.

**Next steps:** pull the T12 line items to confirm the management fee, vacancy, concessions and any one-time items; get the actual tax rate and reassessment practice; get an insurance quote; and get an exit cap and growth assumptions so the 5-year IRR and equity multiple can be modeled.

## 7. Confidence and Uncertainty Flags

**Confidence: MEDIUM (0.6).** The arithmetic is cross-checked. The inputs are T12 totals plus five stated assumptions, and only the tax line could be checked at the line-item level.

```json
"uncertainty_flags": [
  {"field_name": "unit_count", "reason": "assumed", "impact": "All per-unit metrics, reserves (A1)"},
  {"field_name": "purchase_price", "reason": "assumed", "impact": "Cap rate, loan size, tax reassessment (A2)"},
  {"field_name": "loan_terms", "reason": "assumed", "impact": "Debt service, DSCR, cash-on-cash; not a lender quote (A3)"},
  {"field_name": "replacement_reserves", "reason": "assumed", "impact": "$63,000 of OpEx (A4)"},
  {"field_name": "property_tax_rate", "reason": "assumed", "impact": "$356,250 tax line; jurisdiction unknown (A5)"},
  {"field_name": "management_fee", "reason": "unverified", "impact": "Up to -$149K NOI; DSCR could fall to 1.18x"},
  {"field_name": "vacancy_concessions_other_income", "reason": "unverified", "impact": "EGI held at T12; no market vacancy floor applied"},
  {"field_name": "other_opex_line_items", "reason": "unverified", "impact": "$796,833 of non-tax OpEx accepted without category benchmarking"},
  {"field_name": "closing_costs", "reason": "estimated", "impact": "Excluded from equity; cash-on-cash overstated"}
]
```
