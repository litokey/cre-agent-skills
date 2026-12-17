---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Hospitality Financing Fit

Map a hotel, inn, short-term rental (STR) property or mixed-use asset with nightly or event income to the lender lanes that will quote it, build the lender's sizing NOI, name the test that controls proceeds, and list the structure a lender will require.

---

## When to Use This Skill

Use this skill when sizing acquisition or refinance debt for a hotel, motel, inn, bed-and-breakfast, STR building or portfolio, or a mixed-use property where STR, event or hospitality income is material. Use it before calling lenders.

Inputs come from [Hotel Underwriting Model Builder](skills/hospitality/hotel-underwriting-model-builder.md), [STR Revenue and Operating Model](skills/hospitality/str-revenue-and-operating-model.md), [Event Venue Revenue Analyst](skills/hospitality/event-venue-revenue-analyst.md) and [STR Permit and Compliance Screen](skills/hospitality/str-permit-and-compliance-screen.md). Lender outreach and quote comparison are in the financing pack ([Lender Outreach](skills/financing/lender-outreach.md), [Quote Comparator](skills/financing/quote-comparator.md)).

Educational decision support, not financing, legal or tax advice. Only a lender produces terms.

---

## What You'll Need to Provide

- Property type and income mix by stream (rooms or STR, events, F&B, long-term rent, other)
- Trailing 12 and 24 months of monthly operating statements, and the underwritten case
- Permit status for every stream (STR permit, occupancy permit, liquor model), with dates
- Franchise and management agreements, PIP, if a hotel
- Owner-operator or passive landlord; whether the owner lives on site
- Requested loan, price or value, sponsor liquidity and hospitality experience
- Existing debt terms if refinancing

---

## Mission

Tell the sponsor which lanes are realistic, what NOI each lane will size on, which test controls, how far proceeds fall when unverified income is removed, and what reserves and structure to expect.

---

## Strategy

### Step 1: Classify the Asset

- HOTEL (branded or independent, USALI statements)
- SMALL LODGING (inn, B&B, STR building or portfolio)
- MIXED USE WITH HOSPITALITY (nightly or event income alongside long-term rent, retail or kitchens)
- OWNER-OCCUPIED OPERATING BUSINESS (the borrower runs the business on site)

Lanes and sizing rules are in `knowledge/hospitality-lender-criteria.md`.

### Step 2: Build the Lender's Sizing NOI

Start from trailing 12 months, then:

- Apply a management fee of at least 3%-5% of EGI even if self-managed (CREFC Underwriting Principles); 3% is a common hotel base fee (HVS, April 2024)
- Deduct an FF&E reserve, commonly 4% of total revenue in hotel loan documents (Hotels magazine, 2024-11-04)
- Remove or replace income whose permit is paused, enjoined or unverified: replace STR income with the long-term rent equivalent, and drop event income whose occupancy permit or liquor model is unverified
- Remove projected ramp-up that is not in trailing results
- Exclude the owner's own unit from income

Show results as given and with each adjustment, so the reader sees which adjustment moved proceeds.

### Step 3: Run the Tests

- DSCR on amortizing debt service; debt yield; LTV
- Run on in-place and underwritten NOI separately
- Monthly or quarterly coverage in the weakest season
- Name the single controlling test

### Step 4: Match Lanes

Score each LIKELY / CONDITIONAL / UNLIKELY with a reason:

- Relationship bank
- SBA 7(a) or 504: only if the borrower operates the business. Passive landlords are ineligible (13 CFR 120.110(c)). Practitioner summary (MMCG, 2026-09-12): 7(a) needs 1.15x operating DSCR on EBITDA, lenders often want 1.25x, and under SOP 50 10 8.1 (loans numbered on or after 2026-10-01) a first-time change of ownership must show 1.25x on historical cash flow, projections excluded. Confirm with the lender.
- CMBS: stabilized branded hotels with franchise term beyond loan term
- Debt fund / bridge: PIP-heavy, rebrand, ramp-up
- Residential DSCR (non-QM): 1-4 unit STR only; DSCR 1.0x minimum, 1.25x+ preferred, 12-24 months of payouts or comps at a discount (The Mortgage Reports, 2026-11-24)
- Fannie Mae 1-unit investment: STR income counts only if the property is legally permitted as an STR including local registration and licensing, at 50% of gross rent on a purchase (Selling Guide B3-3.8-03, 2026-09-02)

### Step 5: Structure and Reserves

Name each mechanism and its trigger; do not invent dollar amounts:

- FF&E reserve (monthly), PIP reserve or holdback
- Seasonality reserve where weak-quarter coverage is below 1.0x
- Springing cash management on DSCR / debt-yield trigger or franchise / manager event
- Franchisor comfort letter; manager subordination
- Liquor: separate licensed operator or caterer structure; licenses do not transfer on a Missouri sale
- Permit covenants: lender may require STR or event permits to be maintained, with a cure or paydown if lost
- Recourse carve-outs: PIP completion, brand termination, permit violations

### Step 6: Context and Verdict

- Sector context, dated: lodging CMBS delinquency 5.94% in November 2026 (Trepp via CRE Daily, 2026-12-02); 6.4% in March 2026 (KBRA). Context only; does not size this loan.
- Verdict and the controlling test, and the proceeds gap vs request.

---

## Output Format

```markdown
# Hospitality Financing Fit
## Property / Class: HOTEL | SMALL LODGING | MIXED USE WITH HOSPITALITY | OWNER-OCCUPIED OPERATING BUSINESS
## Requested loan / value:
## Verdict: FINANCEABLE NOW | FINANCEABLE WITH STRUCTURE | BRIDGE ONLY | NOT FINANCEABLE AT REQUESTED PROCEEDS

### Sizing NOI
| Line | As given | Lender-adjusted | Note |
| Trailing NOI | | | |
| Management fee to lender minimum | | | |
| FF&E reserve | | | |
| Permit haircut (STR -> LTR, events) | | | |
| Owner unit excluded | | | |
| Sizing NOI | | | |

### Tests
| Test | In-place | Underwritten | Weakest quarter | Controls? |
| DSCR | | | | |
| Debt yield | | | | |
| LTV | | | | |
| Supportable loan | | | | |

### Lender Lanes
| Lane | Fit | Reason |

### Structure
| Mechanism | Trigger | Purpose |

### Gap and Next Steps
### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Sizing NOI shows management fee at lender minimum and an FF&E reserve
- Every stream with unverified permits haircut or replaced, shown as given and adjusted
- Owner unit excluded from income
- In-place and underwritten tests not blended; weakest season tested
- One controlling test named
- SBA only for operating businesses; residential DSCR and Fannie only for 1-4 unit STR
- Dated sources for every market figure; no rates or reserves presented as quotes

---

## When Data is Missing

- No monthly statements: seasonality unknown; rate LOW and assume a seasonality reserve
- No permit evidence: size on the long-term rental and verified streams only
- No franchise or management agreement for a hotel: lane fit for CMBS is UNLIKELY until produced
- No sponsor information: bank and SBA fit uncertain

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | 24 months monthly statements, permits verified, agreements and PIP in hand, sponsor known |
| MEDIUM | 12 months statements, some permits unverified |
| LOW | Projections only or permit status unknown for material income |

---

## Related Knowledge Bases

- [Hospitality Lender Criteria](knowledge/hospitality-lender-criteria.md)
- [Hospitality Benchmarks](knowledge/hospitality-benchmarks.md)
- [Local STR Regulation](knowledge/local-str-regulation.md)
- [Underwriting Calculations](knowledge/underwriting-calc.md)

## Research Basis

- [Hospitality Financing Fit Research](research/hospitality/hospitality-financing-fit-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
