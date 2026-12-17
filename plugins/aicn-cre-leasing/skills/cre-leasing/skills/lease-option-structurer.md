---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Lease Option Structurer

Design, price, and collision-check lease option packages: renewal, expansion, contraction, termination, ROFO, ROFR, and purchase rights.

---

## When to Use This Skill

Use this skill when a tenant asks for options, when an owner wants to know what in-place options cost before a sale or refinance, or when a new option might collide with rights already granted to other tenants.

---

## What You'll Need to Provide

- Property type, total area, market position, hold and financing plans
- Tenant profile: area, rent, term, credit, growth or contraction outlook
- Every in-place option in the building: holder, space, trigger, notice dates, rent formula
- Proposed new options and their terms, if known
- Landlord constraints: loan documents (consent rights, SNDA), planned sale, redevelopment plans
- Market rent and volatility evidence for option pricing

---

## Mission

Make the cost of each option visible before it is granted, design option terms that give the tenant what it needs at the lowest landlord cost, and catch conflicts between rights.

---

## Strategy

### Step 1: Inventory and Collision Check

Build an option map: holder, option type, space affected, trigger window, notice deadline, rent formula. Flag:

- two rights over the same space (two ROFOs, ROFO plus expansion)
- options that survive a sale or bind a lender after foreclosure
- options whose notice windows overlap a planned sale or refinance
- purchase rights or sale ROFRs on the building

### Step 2: Classify Each Requested Option

Use the option table in `knowledge/leasing-economics.md`. For each: who benefits, what the landlord gives up, and what the cost driver is.

### Step 3: Price

| Option | Pricing approach |
|---|---|
| Fixed-rent renewal | Probability-weighted shortfall of fixed rent vs expected market rent at exercise, discounted |
| FMV renewal | Low direct cost; price the dispute mechanics and whether FMV includes concessions |
| Expansion / must-take | Cost of holding space (lost or delayed leasing), adjacency constraints |
| Contraction | Re-leasing cost of returned space net of fee |
| Termination | Fee vs unamortized TI + LC + free rent + downtime cost; residual is landlord cost |
| ROFO | Marketing delay, modest chilling effect |
| ROFR | Stronger chilling effect; third parties discount space or a building subject to a match right |
| Purchase option | Sale and financing impairment; requires appraisal and attorney input |

State all probabilities and volatility inputs as assumptions.

### Step 4: Design Terms

For each option recommend: notice window, exercise conditions (no default, tenant in occupancy, minimum area), rent formula and FMV definition, arbitration or appraisal mechanics, personal-to-tenant or transferable, lender subordination.

### Step 5: Value and Lender Impact

Show NOI and value effect of the package, and which items lenders, buyers, or appraisers will discount (ROFR on sale, termination rights in the loan term, fixed-rent renewals below market).

---

## Output Format

```markdown
# Lease Option Package
## Property:
## Tenant (business):

### In-Place Option Map
| Holder | Option | Space | Window / Notice | Rent Formula | Collision? |
|---|---|---|---|---|---|

### Requested Options: Cost and Design
| Option | Landlord cost (PV) | Recommended terms | Accept / Modify / Reject |
|---|---:|---|---|

### Package Value Impact
- NOI / value:
- Lender / buyer view:

### Flags for Attorney / Lender
- ...

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every in-place option on affected space listed before new options are recommended
- Termination fees compared to unamortized costs
- FMV renewals define FMV and the dispute process
- Options checked against loan documents and planned sale timing
- Probabilities and volatility labeled as assumptions

---

## Red Flags & Dealbreakers

- ROFR on sale of the building or a large block
- Termination right inside the loan term without lender consent
- Fixed-rent renewal well below expected market at exercise
- Two tenants with rights to the same space
- Options transferable to assignees without landlord approval

---

## When Data is Missing

- In-place options unknown: stop and require lease abstracts for affected space
- Market volatility unknown: show cost at two volatility cases
- Loan documents unavailable: flag every option as needing lender review

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Full option inventory, loan documents, market evidence |
| MEDIUM | Option inventory complete; market pricing partly assumed |
| LOW | In-place options incomplete |

---

## Related Knowledge Bases

- [Leasing Economics](knowledge/leasing-economics.md)
- [Underwriting Calculations](knowledge/underwriting-calc.md)

## Research Basis

- [Lease Option Structurer Research](research/leasing/lease-option-structurer-research.md)

## Source Lineage

Adapted from `lease-option-structurer` in [mariourquia/cre-skills-plugin](https://github.com/mariourquia/cre-skills-plugin) (Copyright 2026 Mario Urquia, Apache License 2.0). Condensed and rewritten for this repository's skill format; see NOTICE.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
