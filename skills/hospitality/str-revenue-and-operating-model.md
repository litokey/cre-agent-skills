---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# STR Revenue and Operating Model

Build a unit-by-unit short-term rental (STR) revenue and operating model from nightly drivers, net it down through platform fees, taxes and turnover costs, and compare it with the long-term rental alternative before anyone counts STR income in a value or a loan.

---

## When to Use This Skill

Use this skill when a deal has one or more units rented by the night: a dedicated STR building, STR units inside a mixed-use property, a small inn or bed-and-breakfast, or a residential conversion pitched on Airbnb or Vrbo income. Use it before the full underwrite, so the STR line that goes into the pro forma is built from drivers and has a long-term rental fallback.

This skill builds revenue and unit-level operating cost. Whether the STR use is legal is [STR Permit and Compliance Screen](skills/hospitality/str-permit-and-compliance-screen.md); run it first or alongside. Hotels with brands and USALI statements go to [Hotel Underwriting Model Builder](skills/hospitality/hotel-underwriting-model-builder.md). Debt sizing is [Hospitality Financing Fit](skills/hospitality/hospitality-financing-fit.md).

Educational decision support, not financial, tax or legal advice. Tax treatment of STR income and losses is a CPA question; permits and lodging-tax liability are attorney and CPA questions.

---

## What You'll Need to Provide

- Unit list: bedrooms, baths, sleeps, finish level, parking, whether each unit is separately bookable
- Operating history if any: 12-24 months of platform payout reports (nights, ADR, cleaning fees collected, platform fees, taxes collected by the platform)
- Comparable listings: at least three, with nightly rate, occupancy or nights booked, and source (AirDNA, MLS rental data, property manager)
- Seasonality: monthly or quarterly occupancy and rate pattern for the market
- Fee setup: platform and pricing model (Airbnb host-only vs split fee, Vrbo, direct), cleaning fee charged to guests, minimum stay
- Costs: cleaning per turn, laundry, supplies, utilities, internet, software, property manager quote, insurance (STR-specific), repairs, furnishing replacement
- Taxes and fees for the jurisdiction (lodging, sales, STR license fees) and who remits each
- Long-term rental market rent for each unit, for the fallback case
- Owner-use nights, if any

---

## Mission

Produce an STR line that a lender or investment committee can trace: nights x rate, less every leak between the guest's payment and the owner's NOI, with every assumption labeled, compared side by side with the long-term rental income the same units would earn if STR use is barred or fails.

---

## Strategy

### Step 0: Confirm Fit and Legality Status

- If the property is a branded or full-service hotel, stop and use the hotel model.
- Pull the STR permit status from [STR Permit and Compliance Screen](skills/hospitality/str-permit-and-compliance-screen.md) or `knowledge/local-str-regulation.md`. If permits are paused, enjoined, capped or unverified, say so at the top and make the long-term rental case the base case, with STR as upside.

### Step 1: Build Available Nights

- Units x days in year, less blocked nights (owner use, renovation, seasonal closure). Owner-use nights are not vacant nights; remove them from available nights and say so.
- Apply minimum-stay and turnover rules: a 2-night minimum caps the number of turns.

### Step 2: Set Occupancy and ADR by Season

- Build at least four seasons or twelve months. Annual averages hide the months that break coverage.
- Anchor to trailing payouts where they exist. Where they do not, use comps and state the source and date. AirDNA showed St. Louis at $152 ADR and 62% occupancy on a trailing-12-month basis (updated 2026-12-15); market averages are a reference, not the subject's rate.
- Haircut projections for a new listing: no reviews, ramp-up period, and the market outlook (AirDNA's 2026 outlook expected U.S. STR occupancy to decline through 2026). Label every rate and occupancy figure [A] unless it comes from the subject's payouts.

### Step 3: Gross to Net Revenue

Show each line separately:

| Line | Treatment |
|---|---|
| Room revenue | Nights sold x ADR (ADR before cleaning fees and taxes) |
| Cleaning fees collected | Revenue; offset by cleaning cost below |
| Platform fee | Host-only fee (Airbnb 15.5% from 2026 for hosts on property-management software) or split fee (about 3% host side). Apply to the booking subtotal the platform uses |
| Guest-paid taxes | Pass-through. Exclude from revenue and expense, but list them, because guests compare all-in price |
| Operator-paid license fees | Expense (e.g. St. Louis Ord. 72095: 3% of rent, quarterly, paid by the operator) |

### Step 4: Unit Operating Costs

- Cleaning and laundry per turn x number of turns (nights sold / average stay)
- Supplies and consumables per occupied night
- Utilities, internet, streaming, smart locks, pricing and channel software
- Property manager fee as a percent of revenue, from a written quote; no repo default
- Repairs, furniture and linen replacement (STR wear is higher than long-term rental)
- STR-specific liability and property insurance
- Sanity-check the total: practitioner estimates put STR operating cost at 30%-50% of gross revenue (Rabbu, cited by The Mortgage Reports, 2026-11-24). Outside that band, explain why.

### Step 5: Long-Term Rental Fallback

- Same units, market rent, vacancy and long-term operating costs.
- Show the STR premium: STR NOI minus long-term NOI, in dollars and percent. A thin premium means the STR risk is not paid for.
- If permits are not confirmed, this is the base case.

### Step 6: Stress Tests

At minimum:

1. Occupancy -10 points
2. ADR -10%
3. Platform moves from split to host-only fee (or the reverse, if relevant)
4. Permit loss: all STR units convert to long-term rental
5. Combined: occupancy -10 points and ADR -10%

### Step 7: Flag Tax and Federal Items

- Average stay of seven days or less can take the activity out of the passive "rental activity" definition (Treas. Reg. 1.469-1T(e)(3)(ii)(A)). Report the modeled average stay and flag it for the CPA. Do not conclude.
- A building of more than five rooms for rent, or one the owner does not occupy, may be a place of lodging under ADA Title III (42 U.S.C. 12181(7)(A)). Flag for the attorney.

---

## Output Format

```markdown
# STR Revenue and Operating Model
## Property / Units:
## Permit status (from screen, with date): CONFIRMED | PAUSED / ENJOINED | UNVERIFIED | BARRED
## Base case used: STR | LONG-TERM RENTAL (STR as upside)

### Available Nights
| Unit | Days | Blocked (owner / reno) | Available nights |

### Seasonal Drivers
| Season | Months | Occupancy [A] | ADR [A] | RevPAR | Source |

### Revenue Build (annual)
| Line | Amount | Basis |
|---|---:|---|
| Room revenue | | nights x ADR |
| Cleaning fees collected | | turns x fee |
| Less platform fee | | % and model |
| Net revenue to owner | | |
| Guest-paid taxes (pass-through, memo) | | |

### Operating Costs
| Line | Annual | Per occupied night | Basis |
| Operator license fees | | | |
| Total operating cost | | | % of gross |

### STR vs Long-Term Rental
| Case | Revenue | Opex | NOI | Premium vs LTR |

### Stress Tests
| Scenario | NOI | Change vs base |

### Flags for CPA / Attorney
- Average stay modeled: X nights (7-day test)
- ADA place-of-lodging question
- Lodging tax remittance (platform vs operator)

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every rate and occupancy figure is labeled [A] or tied to payouts or a dated comp source
- Platform fee model stated, and the fee applied to the right base
- Guest-paid taxes excluded from revenue; operator-paid fees included in expense
- Cleaning revenue and cleaning cost shown gross, not netted
- Long-term rental fallback built with its own costs, and used as base case when permits are not confirmed
- Seasonal build present; no annual average alone
- Owner-use nights removed from available nights
- Average stay computed and the 7-day item flagged for the CPA
- Not-advice line and attorney / CPA flags present

---

## When Data is Missing

- No payout history: build from at least three comps, haircut occupancy for ramp-up, and rate confidence LOW
- No property manager quote: show NOI before management and with a placeholder fee labeled [A]
- No local tax table: list the taxes as unverified and run the model with operator-paid fees at zero and at a stated placeholder
- No long-term rent: get a rent comp before finishing; a model with no fallback is incomplete
- No permit status: STR income is unverified; long-term rental is the base case

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | 12+ months of the subject's payouts, permit confirmed in writing, manager quote, local tax table, long-term rent comps |
| MEDIUM | Comps and partial history, permit status known but not in writing, most costs quoted |
| LOW | Market averages only, permit status unknown or paused, costs estimated |

---

## Related Knowledge Bases

- [Hospitality Benchmarks](knowledge/hospitality-benchmarks.md)
- [Local STR Regulation](knowledge/local-str-regulation.md)
- [Hospitality Lender Criteria](knowledge/hospitality-lender-criteria.md)
- [Underwriting Calculations](knowledge/underwriting-calc.md)

## Research Basis

- [STR Revenue and Operating Model Research](research/hospitality/str-revenue-and-operating-model-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
