---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Section 1031 Exchange Coordinator

Plan and track a like-kind exchange from the sale of the relinquished property through the purchase of the replacement property: deadlines, identification, qualified intermediary mechanics, boot math, and the split between real property, personal property, and any owner-occupied residence on mixed-use deals.

---

## When to Use This Skill

Use this skill when a seller wants to defer gain by exchanging into other real property, when a buyer is the replacement-property leg of an exchange, or when a mixed-use property with an operating business, an STR, or an owner's residence is on either side of an exchange. Start it before the relinquished-property PSA is signed: the exchange agreement, QI, and assignment language must be in place before the sale closes.

---

## What You'll Need to Provide

- Relinquished property: address, expected sale price, adjusted basis (CPA), existing debt, closing date, title-holding entity
- Replacement candidates: addresses, prices, expected debt, target closing dates
- Taxpayer entity on both legs (individual, LLC, partnership) and whether it is disregarded for tax
- Use of each space on both properties: investment rental, operating business, STR, owner's residence, personal use days
- Personal property in either deal: FF&E, kitchen equipment, inventory, booking systems, trade name
- Qualified intermediary name and exchange agreement, if engaged
- Any related party on either side
- Tax return due date and whether the taxpayer will extend

---

## Mission

Keep the exchange inside the rules the taxpayer's CPA and QI will apply: every deadline calendared from the actual transfer date, identification valid, no actual or constructive receipt of funds, boot measured and minimized, and every mixed-use allocation documented for the CPA.

---

## Strategy

### Step 1: Eligibility Screen

Check each property against `knowledge/section-1031-exchange-rules.md` section 1:

- Held for investment or business use, not primarily for sale
- Same taxpayer sells and buys (watch entity changes, partnerships, drop-and-swap)
- Real property only; list every item of personal property separately
- Owner's residence or personal-use days present: route to Step 5
- Ground leasehold on either side: confirm 30+ years remain (Treas. Reg. 1.1031(a)-1(c)(2)); have counsel say how options count
- Related party on either leg: flag IRC 1031(f) two-year rule

Output a pass / needs-CPA / fails call per item. Never state that the exchange qualifies; state what the CPA must confirm.

### Step 2: Structure and Parties

- Forward (sell first), reverse (buy first through an EAT under Rev. Proc. 2000-37), or improvement exchange
- QI engaged before closing; confirm the QI is not a disqualified person (taxpayer's attorney, CPA, broker, or employee within 2 years, other than for routine services)
- Exchange agreement limits taxpayer access to funds per Treas. Reg. 1.1031(k)-1(g)(6)
- PSA language: cooperation clause on both legs, assignment of the PSA to the QI, no added cost or delay to the counterparty
- QI fidelity bond, segregated account, and wire-confirmation procedure (call-back to a known number; wire fraud is the largest operational risk)

### Step 3: Calendar

From the recorded transfer date of the relinquished property:

| Date | Event |
|---|---|
| Day 0 | Relinquished property closes; proceeds to QI |
| Day 45 (midnight) | Written, signed identification delivered to QI |
| Day 180 or return due date, whichever is earlier | Replacement property received |
| Return due date | Extend if day 180 falls after the unextended due date |

Add the replacement PSA milestones (inspection, financing, title, closing) and flag any that fall after day 180. Calendar days count; there is no weekend extension.

### Step 4: Identification Plan

- Choose the rule: three-property, 200%, or 95%
- Rank backups; identify enough to survive one failed deal
- Describe each property unambiguously (address or legal description; units or portion if partial)
- For improvement exchanges, describe the improvements; only those in place at receipt count

### Step 5: Mixed-Use Allocation

| Component | Treatment | Evidence |
|---|---|---|
| Building, land, structural components | Like-kind real property | Appraisal |
| FF&E, kitchen equipment, event furniture, inventory | Personal property; boot if received, taxable if sold | Bill of sale with values; equipment list |
| Goodwill, trade name, booking pipeline | Intangible; not like-kind | Separate purchase agreement or schedule; IRC 1060 / Form 8594 if a business is sold |
| Owner's residence | IRC 121 exclusion first, 1031 for the rest (Rev. Proc. 2005-14) | Square footage or appraisal split; ownership and use dates |
| STR or vacation unit with personal use | Rev. Proc. 2008-16 safe harbor test by year | Rental and personal-use day logs |

Allocate price, basis, and debt to each component by one consistent method and document it for the CPA. Flag any fixture (hood, walk-in, built-in bar) whose classification needs counsel.

### Step 6: Boot and Replacement Targets

Using section 5 of the knowledge base:

- Net sale price and net equity to reinvest
- Debt relieved and debt to replace (or cash to add)
- Cash and personal property boot expected
- Estimated recognized and deferred gain (CPA to confirm)
- Minimum replacement price and minimum new debt for full deferral

Show a table for the base case and for each identified replacement.

### Step 7: Closing Coordination

- Relinquished closing: settlement statement shows proceeds to QI; no proceeds, deposit refunds, or prorations paid to the taxpayer
- Replacement closing: QI funds, deed to the same taxpayer, exchange expenses paid from exchange funds only where they qualify
- Collect for the CPA: both settlement statements, exchange agreement, identification notice, QI ledger, allocation schedule, Form 8824 data
- Related-party exchanges: calendar the 2-year holding period

---

## Output Format

```markdown
# Section 1031 Exchange Plan
## Taxpayer: | Relinquished property: | Transfer date:

### Eligibility Screen
| Item | Finding | Status (pass / needs CPA / fails) | Source |
|---|---|---|---|

### Exchange Calendar
| Milestone | Date | Rule | Status |
|---|---|---|---|

### Identification Plan
| Rank | Property | Price | Rule used | Backup | Notes |
|---|---|---|---|---|---|

### Mixed-Use Allocation
| Component | Value | Real / personal / residence | Treatment | Evidence |
|---|---|---|---|---|

### Boot and Reinvestment Targets
| Measure | Relinquished | Replacement target | Gap | Note |
|---|---|---|---|---|

### Action List
| Action | Owner (taxpayer / QI / CPA / attorney / lender) | Due | Status |
|---|---|---|---|

### Items for CPA, Tax Counsel, QI
-

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Calendar built from the actual transfer date, with day 45 and day 180 and the return due date
- QI checked against the disqualified-person rule
- Same taxpayer on both legs
- Every item of personal property and every residence portion separately valued
- Boot computed for cash and debt, with the netting rule applied
- Every rule cited to the knowledge base or a primary source; every value labeled as provided or assumed
- No statement that the exchange qualifies; CPA confirmation listed

---

## Red Flags & Dealbreakers

- Sale has closed with no QI and proceeds went to the seller: the exchange is likely lost
- Replacement closing scheduled after day 180 or after the unextended return due date
- Identification letter missing, unsigned, late, or vague
- Buyer entity differs from the seller entity
- Over-identification without a 95% plan
- Operating-business assets, owner's residence, or STR personal use not separated
- Related-party seller of replacement property
- Ground leasehold replacement with under 30 years left

---

## When Data is Missing

- Basis unknown: show realized gain as a range and mark it for the CPA
- Transfer date unknown: build the calendar from the scheduled closing and mark every date provisional
- Allocation unknown: show a 0% / 10% / 20% personal-property sensitivity on boot, labeled as assumption
- Use history unknown for a dwelling unit: mark the Rev. Proc. 2008-16 test as untested

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Exchange agreement, executed PSAs, basis schedule from CPA, allocation appraisal, actual transfer date |
| MEDIUM | PSAs and QI in place; basis or allocation estimated |
| LOW | Planning stage; no QI, no basis, no replacement under contract |

---

## Related Knowledge Bases

- [Section 1031 Exchange Rules](knowledge/section-1031-exchange-rules.md)
- [Property-Type Closing Matrix](knowledge/property-type-closing-matrix.md)
- [Ground Lease Structures](knowledge/ground-lease-structures.md)
- [Legal Checklist](knowledge/legal-checklist.md)

## Research Basis

- [Section 1031 Exchange Coordinator Research](research/closing/section-1031-exchange-coordinator-research.md)
- [Section 1031 Exchange Rules Research](research/closing/section-1031-exchange-rules-research.md)

## Source Lineage

Original to this repository.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
