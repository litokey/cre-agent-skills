# Renew vs Trade-Out Analysis

**Short answer:** Renew. The tenant's proposal as written is worth about **$998,000 NPV**. Re-leasing is worth about **$787,000**, so renewal comes out about **$212,000** ahead. Renewal still wins if the space re-leases with zero downtime. The renewal starting rent at which we'd be indifferent is about **$23.84/RSF**, roughly $5 below what the tenant offered. This is a recommendation for the owner to decide.

## Property / Suite: Suite 400, 10,000 RSF, full-service gross (office assumed)
## Tenant (business): Regional engineering firm, about 40 staff, no guaranty, 7 years of on-time payment
## Expiration and notice dates: Expires in about 90 days (around mid-March 2027). No renewal options remain, so there's no notice date to protect. Timing pressure falls on both sides.

---

### Current Lease

| Item | Value |
|---|---|
| In-place rent | $30.00/RSF FSG ($300,000/yr) [A1] |
| Market rent (broker view) | $33.00/RSF FSG [A3] |
| In-place vs market | -$3.00/RSF (-9.1%) |
| Tenant's renewal ask vs in-place | -$1.00/RSF (-3.3%) yr 1, plus 3 months free and $15 TI |
| Tenant's renewal ask vs market | -$4.00/RSF (-12.1%) yr 1 |
| Remaining term / options | About 3 months, no options |
| Unamortized TI / LC | Not provided. It doesn't affect the forward comparison (it's sunk either way), but it does matter for book write-offs if the tenant leaves |
| Build-out reusability | Not provided. TI $15 vs $35 suggests the renewal reuses the existing improvements |

### Conventions Used (same on both paths)

- 8% annual rate, discounted monthly (r/12 = 0.667%). Rent is received at the end of each month, m = 1, 2, … (per the `leasing-economics.md` formula).
- Month 0 = lease expiration / renewal commencement. The remaining 90 days of in-place rent are identical on both paths and excluded.
- Renewal: TI and LC paid at month 0. Trade-out: make-ready at month 0, then new TI and LC at new-lease start (month 6). New rent runs months 7-66.
- Free rent is gross (no rent at all). Under FSG the landlord pays opex in every month on both paths, so the only incremental opex is the downtime carry (months 1-6).
- 3% bumps apply on each lease anniversary.

### Scenario Comparison

| Metric | Renewal (tenant proposal) | Trade-Out (broker market) |
|---|---:|---:|
| Rent (yr 1) | $29.00/RSF | $33.00/RSF |
| Rent (yr 5) | $32.64/RSF | $37.14/RSF |
| Scheduled gross rent, 60 mo (before free) | $1,539,649 | $1,752,015 |
| Free rent | 3 mo = $72,500 (PV $71,544) | 4 mo = $110,000 (PV $103,962) |
| TI | $150,000 (t=0) | $350,000 (PV $336,321 at mo 6) |
| LC | $40,000 (t=0) | $80,000 (PV $76,873 at mo 6) |
| Make-ready | 0 | $15,000 (t=0) |
| Downtime (months) | 0 | 6 |
| Carry during downtime | 0 | $60,000 nominal (PV $58,625) |
| PV of rent collected | $1,188,066 | $1,273,367 |
| **Lease NPV (from month 0)** | **$998,066** | **$786,548** |
| **Renewal advantage** | **+$211,518** | |
| Discounted NER, 60-mo lease only | **$24.28/RSF** | $21.78/RSF (valued at its own start, before downtime and carry) |
| Trade-out all-in, leveled over 66 mo from today | n/a | $17.72/RSF |
| Undiscounted NER, excl. LC (broker/CompStak convention) | **$26.34/RSF** | $25.84/RSF |
| Undiscounted NER, incl. LC | **$25.54/RSF** | $24.24/RSF |

How the renewal NER figures are built:
- **Discounted NER:** NPV $998,066 x [0.00667 / (1 - 1.00667^-60)] x 12 / 10,000 = **$24.28/RSF**.
- **Undiscounted NER:** ($1,539,649 - $72,500 free - $150,000 TI) / (5 yrs x 10,000 RSF) = **$26.34/RSF**. If LC is also deducted, it's $25.54/RSF.
- Average face rent is $30.79/RSF. The ask comes in below in-place rent in year 1 and climbs above it from year 3.

Notice the undiscounted NERs are only $0.50 apart, but the discounted lease-only NERs are $2.50 apart in renewal's favor. The trade-out's larger upfront TI and LC and its longer free-rent period weigh more once discounting is applied. Once you add downtime, carry and make-ready, the trade-out falls to $17.72/RSF all-in.

### Breakevens

- **Downtime breakeven: none in positive months.** With zero downtime the trade-out NPV is $880,158, still **$117,908 behind** renewal. Each month of downtime costs about $15,500 more:

| Downtime (mo) | Trade-out NPV | Renewal advantage |
|---:|---:|---:|
| 0 | $880,158 | $117,908 |
| 3 | $832,887 | $165,179 |
| 6 (base) | $786,548 | $211,518 |
| 9 | $741,124 | $256,942 |
| 12 | $696,597 | $301,469 |

- **Renewal rent breakeven: $23.84/RSF starting rent.** This holds the tenant's other terms fixed (3% bumps, 3 months free, $15 TI, $4 LC). Below that, re-leasing wins. The tenant's $29.00 is $5.16 above it.
- **Market rent the trade-out would need to tie:** $38.48/RSF at 6 months downtime, or $35.94/RSF with zero downtime. Both are well above the broker's $33.00.
- **Sensitivity to the horizon:** the renewal runs 60 months, but the trade-out path runs 66 (6 downtime + 60 lease). The base case gives renewal nothing for months 61-66. Suppose instead the renewal tenant stays months 61-66 at the year-6 rent ($33.62), net of $12 opex. On that equal 66-month horizon, renewal leads by **$282,409** and the indifference rent falls to **$22.69**. The base case is the conservative view for renewal.
- **Trade-out sensitivities (renewal advantage):** market rent $35 gives +$134,344. Market rent $31 gives +$288,691. Six months of new-deal free rent gives +$262,472. New TI of $45 gives +$307,609. None of these flips the answer.

### Probability Overlay (countering vs accepting)

Accepting the proposal is close to certain ($998,066). Countering raises value, but if the tenant walks we get the trade-out ($786,548). Here's the tenant-loss probability at which each counter stops paying for itself:

| Counter (3% bumps, $15 TI, $4 LC) | NPV if accepted | Gain vs proposal | Break-even loss probability |
|---|---:|---:|---:|
| $30.00, 2 mo free | $1,063,540 | +$65,474 | 24% |
| $30.50, 2 mo free | $1,084,432 | +$86,366 | 29% |
| $31.00, 2 mo free | $1,105,325 | +$107,259 | 34% |

These weights rest on judgment, not data. A 40-person firm 90 days from expiry, with 7 years in place and a reusable build-out, is unlikely to relocate over $1-2/RSF. Fit-out and moving on a new space would likely cost it more than the gap. Still, the cost of losing them is about $212,000, so don't push hard.

### Value and Debt Effects

- **Credit / cap rate:** Seven years of on-time payment is a real track record, but there's no guaranty and no financials, so I've treated credit as neutral to modestly positive. A replacement tenant's credit is unknown. Swapping a proven payer for an unknown one doesn't improve the cap rate, and a 6-month vacancy would lower in-place NOI and WALT in the meantime.
- **NOI during downtime:** about $300,000/yr of in-place gross rent ($25,000/month) would be lost, plus $10,000/month of opex with nothing to recover it. That's roughly a $35,000/month swing in NOI against the in-place lease for 6 months, and longer through the 4-month free-rent period.
- **DSCR / sale / refi:** No loan, covenant, maturity or sale timing was provided. If a DSCR test, maturity or sale falls within the next ~12 months, that strengthens the case for renewal further. Please confirm.
- **Co-tenancy / ROFO:** None were provided for Suite 400. Confirm that no other tenant has a ROFO or expansion right into this suite, because that would affect the trade-out path.

### Recommendation (for owner decision)

- **Path: Renew.** Renewal beats re-leasing at every downtime from 0 to 12 months. It also holds up under the market rent, free rent and TI variations tested. The tenant's $29.00 ask is $5.16/RSF above the indifference rent.
- **Opening:** $31.00/RSF, 3% bumps, 2 months free (gross), $15 TI, 60 months (NPV $1,105,325, discounted NER $26.89).
- **Target:** $30.00/RSF (flat to in-place), 3% bumps, 2 months free, $15 TI (NPV $1,063,540, discounted NER $25.88). Another way to package it: $29.00 with no free rent (NPV $1,069,610).
- **Walk-away (for negotiation):** accept the tenant's proposal as written, $29.00 / 3 months free / $15 TI (NPV $998,066). Don't lose the tenant over the gap between that and the target.
- **Economic floor (not a negotiating number):** $23.84/RSF starting rent on the tenant's other terms. Only below that does letting them go make sense.
- **Other levers instead of rent:** ask for a 60-month term with no early termination right, keep TI as an allowance with a deadline and no credit against rent if unused, and set the holdover rate high to get the deal signed within 90 days. Also check whether the $4/RSF renewal LC is actually owed under the listing agreement. If it isn't, that's $40,000 more NPV.
- **Timing:** There's no option, so no notice date applies, but the lease expires in about 90 days. Send the counter promptly so an unsigned deal doesn't push the tenant toward the market.

### Assumptions Used

- [A1] 10,000 RSF and $30.00 in-place rent, both hypothetical.
- [A2] Renewal terms: $29.00, 3% bumps, 3 months gross free, TI $15, LC $4, all paid at month 0. These come from the tenant's proposal and are hypothetical.
- [A3] Market terms: $33.00, 3% bumps, 4 months free, TI $35, LC $8. This is the broker's view, not dated comps.
- [A4] 6 months of downtime is a placeholder, not set from submarket absorption. A red flag doesn't apply because renewal wins even at zero downtime.
- [A5] Carry of $12.00/RSF/yr opex during vacancy plus $1.50/RSF make-ready, both placeholders. It treats all of the opex as continuing while vacant; some utilities and janitorial would drop, which would slightly help the trade-out but nowhere near enough to flip it.
- [A6] 8% discount rate, monthly, end-of-month receipts. The same rate and convention apply to both paths.
- TI for the new deal is paid at its lease start (month 6), per the instruction to pay TI and LC at lease start.
- Any capital needed regardless of outcome (base-building, code) is excluded from both sides. None was identified.
- Office use is assumed from the full-service gross structure and the tenant type.
- No tenant financials, so credit is treated as neutral.

### Confidence Level

**MEDIUM.** The lease terms on both sides are specified, but the market terms are a broker opinion, and downtime and carry are placeholders (no comps or operating statement). The direction of the answer is robust: renewal still wins with zero downtime, at a $35 market rent, or with 6 months of new-deal free rent. The dollar amounts, though, are only as good as the assumptions. Before signing, replace A3-A5 with dated submarket comps and absorption data and the building's actual opex.
