---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Net Effective Rent Comparator

Normalize competing lease proposals, counter-proposals, or comps to one basis and rank them on net effective rent, NPV, and risk, from the landlord's or the tenant's side.

---

## When to Use This Skill

Use this skill when two or more lease deals have to be compared and their face rents, free rent, TI, escalations, terms, or expense structures differ. Typical cases: choosing between prospects for one space, answering a tenant counter, checking a broker's "effective rent" claim, or a tenant comparing buildings.

---

## What You'll Need to Provide

- Side of the analysis: landlord or tenant
- For each proposal: area, term (months), commencement, base rent schedule or starting rent and escalations, free rent (months, gross or net abatement), TI allowance and landlord work, leasing commissions, other concessions
- Expense structure for each: NNN, modified gross, full-service gross, base year or expense stop
- Discount rate, or permission to use a stated default
- For tenant side: estimated operating expenses, build-out cost above allowance, moving and downtime costs
- Tenant credit or guaranty information if risk adjustment is wanted

---

## Mission

Turn proposals that look different on paper into numbers that can be ranked honestly, and show what drives the ranking so the user can negotiate the lever that matters.

---

## Strategy

### Step 1: Normalize Inputs

For every proposal build one row with: area, term, start date, monthly base rent schedule, abatement months and type, TI $/SF and total, landlord work, LC basis and total, other concessions, expense structure.

- Convert all rents to the same unit ($/SF/yr or $/month total).
- Convert gross and NNN deals to the same basis by adding or removing an explicit opex estimate. Label that estimate as an assumption.
- If LC is not given, use the listing agreement; if that is missing, use a labeled assumption from `knowledge/leasing-economics.md`.

### Step 2: Compute Undiscounted NER

`(total base rent - free rent - TI - other concessions) / (term x area)`. Note that this is the broker-comp convention and match it to any comps being cited.

### Step 3: Compute Discounted NER and NPV

Use the discounted formula in `knowledge/leasing-economics.md`, one discount rate for all proposals. Show NPV of the lease, discounted NER, and the payback month (when cumulative rent covers upfront costs).

### Step 4: Tenant-Side Occupancy Cost (if tenant)

Add tenant-paid opex, build-out over allowance, moving, IT, and downtime. Level the PV over the term to an effective annual occupancy cost.

### Step 5: Risk Adjust

- Credit: weaker tenant, higher discount rate or probability-weighted early default case
- Term: shorter term means earlier re-leasing cost; show NPV to a common horizon if terms differ by more than 2 years
- Options: a cheap renewal or a termination right changes value; flag and refer to `lease-option-structurer`
- Specialty use: if the use is event, kitchen, or STR, refer the agreement form to `specialty-use-agreement-reviewer`

### Step 6: Sensitivity and Levers

Show how NER moves with +/- 1 month free rent, +/- $5/SF TI, and +/- 1% escalation. Name the single lever with the largest effect per dollar of concession.

---

## Output Format

```markdown
# Net Effective Rent Comparison
## Space / Property:
## Side: Landlord | Tenant
## Discount Rate: X% (assumption | provided)

### Normalized Proposals
| Item | Proposal A | Proposal B | Proposal C |
|---|---|---|---|
| Area / Term | | | |
| Starting rent / escalation | | | |
| Free rent (gross/net) | | | |
| TI + landlord work | | | |
| LC | | | |
| Expense basis | | | |

### Results
| Metric | A | B | C |
|---|---:|---:|---:|
| Undiscounted NER | | | |
| Discounted NER | | | |
| Lease NPV | | | |
| Payback month | | | |
| Tenant effective occupancy cost (tenant side) | | | |

### Ranking and Why
1. ...

### Sensitivity
| Lever | Change | NER impact |
|---|---|---:|

### Assumptions Used
- ...

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every proposal uses the same discount rate and the same expense basis
- Undiscounted and discounted NER are labeled
- Free rent states whether opex is abated
- LC source is stated (listing agreement or assumption)
- Terms that differ materially are compared to a common horizon
- Every assumed number is labeled as an assumption

---

## Red Flags & Dealbreakers

- A proposal wins only because its term is longer and re-leasing cost after expiry is ignored
- Broker-quoted "effective rent" that excludes TI or uses an undisclosed method
- Unused TI convertible to rent credit, which turns TI into free rent
- Proposal ranking flips within a 1-point change in discount rate: say so plainly
- Tenant credit too weak to support the upfront capital being offered

---

## When Data is Missing

- Missing escalations: model flat and flag
- Missing LC: use a labeled assumption range and show both ends
- Missing opex for a gross-vs-net comparison: show results on each lease's own basis and do not rank across bases
- Missing discount rate: use 8% landlord / tenant's cost of capital if given, and label it

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Full rent schedules, concessions, LC agreement, and opex basis for every proposal |
| MEDIUM | Starting rents, escalations, and concessions known; LC or opex assumed |
| LOW | Headline rent and concessions only, or proposals on different expense bases with no opex estimate |

---

## Related Knowledge Bases

- [Leasing Economics](knowledge/leasing-economics.md)
- [Underwriting Calculations](knowledge/underwriting-calc.md)

## Research Basis

- [Net Effective Rent Comparator Research](research/leasing/net-effective-rent-comparator-research.md)

## Source Lineage

Concept and part of the workflow adapted from `lease-trade-out-analyzer` and `lease-negotiation-analyzer` in [mariourquia/cre-skills-plugin](https://github.com/mariourquia/cre-skills-plugin) (Copyright 2026 Mario Urquia, Apache License 2.0). Rewritten for this repository's skill format; see NOTICE.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
