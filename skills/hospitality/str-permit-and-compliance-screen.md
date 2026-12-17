---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# STR Permit and Compliance Screen

Decide whether short-term rental (STR) income can legally exist at a property before anyone underwrites it: ordinance and enforcement status, permits, zoning, incentive and covenant bars, taxes and who remits them, accessibility and life-safety items, and what transfers on a sale.

---

## When to Use This Skill

Use this skill at LOI or early due diligence on any deal with nightly rentals: dedicated STR properties, STR units in mixed-use buildings, small inns, and buildings a buyer plans to convert to STR. Re-run it before closing, because STR rules change often and are frequently in court.

This skill issues a legality verdict and a checklist with owners and dates. It does not model revenue ([STR Revenue and Operating Model](skills/hospitality/str-revenue-and-operating-model.md)) or review event, kitchen or owner-unit agreements ([Specialty Use Agreement Reviewer](skills/leasing/specialty-use-agreement-reviewer.md)). Title and zoning review across all uses is [Legal and Title Review](skills/due-diligence/legal-title-review.md).

Not legal or tax advice. Every item ends with the person who must confirm it: land-use attorney, city permit office, CPA, insurance broker, or title company.

---

## What You'll Need to Provide

- Address, parcel number, zoning district, and the number of units to be rented by the night
- Whether the owner lives on site, and in which building
- Any city STR permits or registrations held, with numbers and expiry
- Tax incentive status: TIF, abatement, historic credits, affordable-housing covenants
- Title commitment exceptions: deed restrictions, covenants, HOA rules, religious-use or reverter clauses
- Other uses on the same parcel (events, food service, long-term rentals)
- Current operator's tax filings: lodging tax, sales tax, STR license fee returns
- Fire, building and occupancy permits for the buildings

---

## Mission

Return one verdict on whether STR income can be counted, a dated source for every rule relied on, and a list of what must be confirmed, by whom, before the income goes into value or loan sizing.

---

## Strategy

### Step 1: Identify Every Layer of Rule

Work through state, county, city and private layers. Use the checklist in `knowledge/local-str-regulation.md` Section 1. For each, record the ordinance or statute number, the source URL and the date accessed.

### Step 2: Check Enforcement Status, Not Just the Text

- Is the ordinance in force, enjoined, paused, or under appeal? Is the city issuing new permits?
- An enjoined ordinance can become enforceable again. Treat it as a live risk, not as permission.
- City of St. Louis (accessed 2026-12-17): Ord. 71729 requires an STR permit per unit, bans use of STR units for receptions, parties, meetings or events, and denies permits on parcels with TIF or tax abatement. Enforcement has been enjoined since April 2025 and the City paused applications and issuance. Ord. 72095 (2026-02-23) separately requires an STR business license and a 3% of rent fee paid quarterly. Details and sources: `knowledge/local-str-regulation.md`.

### Step 3: Test Parcel-Specific Bars

- Zoning: is STR allowed in the district, and is owner occupancy required?
- Incentives: TIF, abatement or affordable covenants that disqualify STR use
- Title: deed restrictions, covenants, HOA bans, religious-use restrictions or reverters on former institutional property
- Other uses: event or party bans that collide with an event business on the same parcel

### Step 4: Map Taxes and Who Remits

List each tax with rate, authority and remitter. Example, City of St. Louis (accessed 2026-12-17): Convention and Sports Tax 3.5% (RSMo 67.657) and Convention and Tourism Tax 3.75% (RSMo 67.619), filed quarterly by hotels, motels, B&Bs and transient home rentals; Airbnb has collected local taxes on its bookings since 2018-12-01 under a voluntary agreement; Missouri sales tax applies to room charges (RSMo 144.020.1(6), state rate 4.225%); STR license fee 3% (Ord. 72095). Direct bookings and other platforms may leave remittance with the operator. On a purchase, ask for a tax clearance or no-tax-due certificate because of successor liability (see `knowledge/property-type-closing-matrix.md`). CPA confirms.

### Step 5: Accessibility, Life Safety and Occupancy

- ADA Title III treats an inn, hotel, motel or other place of lodging as a public accommodation, except a building with not more than five rooms for rent that the proprietor occupies as a residence (42 U.S.C. 12181(7)(A)). Record room count and owner occupancy per building; flag for the attorney.
- Commercial occupancy permits: in St. Louis a business occupancy permit is re-issued when the business, owner or use changes, with zoning review and building, electrical, mechanical, plumbing and fire inspections (City page updated 2026-02-18).
- Smoke and CO detection, egress, and any STR-specific inspection the ordinance requires.

### Step 6: Transfer and Closing Items

- Permits and licenses are usually personal to the operator and do not transfer; the buyer applies new.
- Platform accounts, reviews and future bookings: who keeps them, and how deposits on post-closing stays are prorated.
- Tax clearance from the seller for lodging and sales tax.

### Step 7: Verdict

| Verdict | Meaning | Underwriting treatment |
|---|---|---|
| PERMITTED | Rules in force, permit held or obtainable, no parcel bar | Count STR income |
| PERMITTED WITH CONDITIONS | Allowed, but caps, owner-occupancy, minimum stays or pending items | Count with stated haircut and conditions |
| UNCERTAIN | Ordinance enjoined, permits paused, or facts unverified | Long-term rental is base case; STR is upside |
| BARRED | Zoning, incentive, covenant or ordinance prohibits | Exclude STR income |

---

## Output Format

```markdown
# STR Permit and Compliance Screen
## Property / Parcel / Zoning:
## STR units: | Owner on site: Y/N (building)
## Verdict: PERMITTED | PERMITTED WITH CONDITIONS | UNCERTAIN | BARRED

### Rules Relied On
| Layer | Rule (number) | Status | Source | Date accessed |

### Parcel Bars
| Item | Finding | Confirm with |

### Taxes and Fees
| Tax / fee | Rate | Authority | Remitter | Confirm with |

### Accessibility, Life Safety, Occupancy
| Item | Finding | Confirm with |

### Transfer Items
| Item | Action before closing | Owner |

### Underwriting Instruction
- STR income treatment:
- Long-term rental base case required: Y/N

### Open Items (by owner: attorney / city / CPA / broker / title)
```

---

## Quality Checks

- Every rule has a number, a source and an access date
- Enforcement status stated separately from the ordinance text
- Parcel checked for TIF, abatement, covenants and other-use conflicts
- Tax table names who remits each tax
- ADA room count and owner occupancy recorded per building
- Verdict matches the evidence; UNCERTAIN whenever a permit cannot be obtained today
- No legal conclusion; each item routed to a named professional

---

## When Data is Missing

- No ordinance found: say so, rate UNCERTAIN, and ask the city in writing
- No title commitment: list covenant and reverter checks as open, especially on former religious, school or institutional property
- No tax history: assume the operator owes all local taxes and request clearance letters
- No zoning confirmation: rate UNCERTAIN, not PERMITTED

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Ordinance and status confirmed in writing by the city within 30 days, title reviewed, tax filings in hand |
| MEDIUM | Public sources checked and dated, title or tax items still open |
| LOW | No dated sources, or ordinance in litigation with no docket check |

---

## Related Knowledge Bases

- [Local STR Regulation](knowledge/local-str-regulation.md)
- [Hospitality Benchmarks](knowledge/hospitality-benchmarks.md)
- [Property-Type Closing Matrix](knowledge/property-type-closing-matrix.md)
- [Legal Checklist](knowledge/legal-checklist.md)

## Research Basis

- [STR Permit and Compliance Screen Research](research/hospitality/str-permit-and-compliance-screen-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
