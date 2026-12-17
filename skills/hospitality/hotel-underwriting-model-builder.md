---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Hotel Underwriting Model Builder

Build a hotel acquisition or refinance underwrite on the USALI structure: rooms and other revenue from occupancy and ADR, departmental and undistributed expenses, management and franchise fees, FF&E reserve, NOI, value, and a competitive-set check, with PIP capital and stress cases.

---

## When to Use This Skill

Use this skill for branded or independent hotels, motels, select-service, extended-stay and full-service properties, and for inns large enough to report on USALI. Use it for acquisitions, refinances, rebrands and hold/sell reviews.

Small STR portfolios and STR units inside other property types go to [STR Revenue and Operating Model](skills/hospitality/str-revenue-and-operating-model.md). Banquet and event space underwritten on its own goes to [Event Venue Revenue Analyst](skills/hospitality/event-venue-revenue-analyst.md). Brand and manager contracts are reviewed by [Hotel Franchise and Management Agreement Reviewer](skills/hospitality/hotel-franchise-and-management-agreement-reviewer.md). Debt sizing is [Hospitality Financing Fit](skills/hospitality/hospitality-financing-fit.md).

Educational decision support, not investment or financing advice.

---

## What You'll Need to Provide

- Keys, room mix, meeting space, F&B outlets, brand and chain scale, year built and last renovation
- Monthly P&L for 24-36 months in USALI format, plus the current-year budget
- Competitive-set reports (occupancy, ADR, RevPAR and their indices) for 12-36 months
- Franchise agreement or FDD fee schedule, and the management agreement
- PIP or property condition report with costs, and capital spending history
- Market data: supply pipeline, demand generators, forecast source and date
- Real estate taxes, insurance quote, ground rent if any
- Purchase price or loan request, and target hold

---

## Mission

Produce a hotel NOI and value that a lender and investment committee can trace line by line to the USALI statements, with fees and reserves at lender standard, the PIP fully funded in the capital plan, and stress cases that show how fast hotel cash flow falls.

---

## Strategy

### Step 1: Normalize the Historical P&L

- Map the seller's P&L to USALI 12th Revised Edition: operated departments, undistributed expenses, GOP, management fees, non-operating items, EBITDA, FF&E reserve, NOI.
- Remove owner items, one-offs and non-recurring income. Put franchise fees where USALI puts them (in departmental and undistributed lines), so margins compare to benchmarks.
- Compute occupancy, ADR, RevPAR, TRevPAR, GOP margin and GOPPAR for each year. Formulas: `knowledge/hospitality-benchmarks.md` Section 1.

### Step 2: Check Position in the Competitive Set

- Occupancy index (MPI), ADR index (ARI) and RevPAR index (RGI): 100 is fair share.
- A hotel above 100 RGI has less room to grow; one well below 100 has upside only if the cause is fixable (brand, condition, management).
- Do not project index gains without a named cause and a capital or operating plan.

### Step 3: Project Rooms Revenue

- Year 1 from trailing 12 months, adjusted for known events (renovation displacement, new supply, demand generators).
- Growth anchored to a dated forecast. As of 2026-12-17: CoStar / Tourism Economics forecast U.S. RevPAR +4.4% for 2026 (2026-08-11) and CBRE forecast +2.5% for 2026 and +2.1% for 2027 (Midyear 2026). Sources differ; cite the one used. Local markets can diverge from national.
- Build occupancy and ADR separately; RevPAR alone hides whether growth is rate or volume.

### Step 4: Other Revenue and Departmental Costs

- F&B, meeting and other operated departments with their own departmental margins
- Fixed and variable split for each expense line, so stress cases flow correctly
- Labor: hotels carry high fixed labor; expenses do not fall in line with revenue

### Step 5: Fees, Fixed Charges and Reserve

| Line | Default (label [A] if not from documents) |
|---|---|
| Base management fee | Actual agreement; else 3.0% of total revenue (HVS: 2%-4%, 3% most common, April 2024) |
| Incentive fee | Only from the agreement: typically 10%-20% of cash flow above an 8%-12% owner return |
| Franchise fees | From the brand FDD Items 5 and 6 or the franchise agreement; HVS median total cost about 11.8% of rooms revenue (2014 guide) is a dated cross-check only |
| Property taxes | Reassessed on purchase price where the jurisdiction does so |
| Insurance | Current quote |
| FF&E reserve | 4% of total revenue (common loan-document assumption); higher if the brand requires |

Lenders underwrite a management fee of at least 3%-5% of EGI even when the owner self-manages (CREFC Underwriting Principles).

### Step 6: Capital Plan and PIP

- PIP cost, timing and displacement (rooms out of service reduce available nights)
- Capital beyond PIP: roofs, HVAC, elevators, life safety
- PIP is a day-one cost in the basis, not a reserve draw

### Step 7: Value and Returns

- Direct cap on NOI after management fee and FF&E reserve
- Price per key, and all-in basis per key after PIP
- If DCF is used: hold, exit cap above entry, selling costs; show unlevered and levered returns

### Step 8: Stress Cases

1. RevPAR -10% and -20%, flowing through the fixed/variable split (show flow-through)
2. ADR flat, expenses +3%
3. PIP overrun 20% and six months of extra displacement
4. Loss of brand (franchise termination): independent operation with RevPAR penalty [A]
5. Combined downside

---

## Output Format

```markdown
# Hotel Underwriting
## Hotel / Keys / Brand / Chain scale:
## Price or loan request: | Price per key: | All-in per key (with PIP):

### Historical Summary (USALI)
| Year | Occ | ADR | RevPAR | TRevPAR | GOP margin | EBITDA | NOI after FF&E |

### Competitive Set
| Period | MPI | ARI | RGI | Comment |

### Underwritten Year 1
| Line | Amount | % of revenue | Basis |
| Rooms revenue | | | occ x ADR x ARN |
| Other revenue | | | |
| Departmental expenses | | | |
| Undistributed expenses | | | |
| GOP | | | |
| Base management fee | | | |
| Property taxes / insurance | | | |
| EBITDA | | | |
| FF&E reserve (4%) | | | |
| NOI | | | |

### Capital Plan
| Item | Cost | Timing | Displacement |

### Value
| Method | Cap rate / discount | Value | Per key |

### Stress Cases
| Case | Revenue | NOI | Change | Flow-through |

### Key Risks
### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- P&L mapped to USALI before any benchmark comparison
- Occupancy and ADR projected separately, growth tied to a dated, named forecast
- Management fee present and at least lender minimum; FF&E reserve below EBITDA
- Franchise fees from the FDD or agreement, not a rule of thumb, unless labeled [A]
- PIP in the basis with displacement
- Stress cases flow through fixed and variable costs; flow-through reported
- Index gains justified by a named cause

---

## When Data is Missing

- No competitive-set report: use market data, label the position UNVERIFIED, and do not project index gains
- No monthly P&L: annual only means seasonality is unknown; rate confidence LOW for debt sizing
- No PIP: request it from the brand before pricing; show value with a PIP placeholder labeled [A]
- No franchise or management agreement: use defaults above, labeled [A]

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | 36 months USALI P&L, comp-set reports, agreements, PIP, tax and insurance quotes |
| MEDIUM | 12-24 months P&L, comp set partial, PIP estimated |
| LOW | Broker pro forma only, no comp set or PIP |

---

## Related Knowledge Bases

- [Hospitality Benchmarks](knowledge/hospitality-benchmarks.md)
- [Hospitality Lender Criteria](knowledge/hospitality-lender-criteria.md)
- [Underwriting Calculations](knowledge/underwriting-calc.md)
- [Risk Scoring](knowledge/risk-scoring.md)

## Research Basis

- [Hotel Underwriting Model Builder Research](research/hospitality/hotel-underwriting-model-builder-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
