---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Lease Negotiation Strategist

Build a negotiation plan for a commercial lease deal: each side's interests, the trade levers, opening / target / walk-away positions, and the financial cost of each concession. Includes scenario modules for the non-standard negotiations that templates miss.

---

## When to Use This Skill

Use this skill when a lease deal is in negotiation and the user needs a plan, not just a comparison: answering a counter, preparing for a renewal meeting, landlord or tenant representation, or a complex situation such as an anchor replacement, sublease consent, exclusive-use dispute, specialty conversion, or ground lease reset.

---

## What You'll Need to Provide

- Side represented: landlord, tenant, or both (dual agency must be disclosed)
- Space, property type, current proposal and counter-proposal history
- Market evidence: comparable deals, vacancy, competing spaces
- The client's constraints: budget for TI and free rent, lender consent requirements, lease form, timing
- Counterparty context: their alternatives, timing pressure, credit, expansion plans
- Any existing lease rights affected: exclusives, co-tenancy, ROFO / ROFR, options held by others

---

## Mission

Give the user a plan they can take into the next conversation: what to ask for, what to give, in what order, and what each give costs in NER and NPV.

---

## Strategy

### Step 1: Interests and Alternatives

For each side list: must-haves, nice-to-haves, deadlines, and best alternative to a negotiated agreement (BATNA). Estimate the counterparty's BATNA from market evidence; label it as an estimate.

### Step 2: Price the Levers

Use `net-effective-rent-comparator` math to price each lever per unit:

| Lever | Unit | Landlord cost | Tenant value |
|---|---|---|---|
| Base rent | $1/SF/yr | | |
| Free rent | 1 month | | |
| TI | $1/SF | | |
| Term | 1 year | | |
| Escalation | 1% | | |
| Options (renewal, expansion, termination) | each | see `lease-option-structurer` | |
| Expense cap / base year | each | | |
| Assignment / sublease flexibility | each | | |
| Security deposit / guaranty / LOC | each | | |

Identify asymmetric trades: levers cheap for one side and valuable to the other (early access, signage, parking, a longer term in exchange for TI).

### Step 3: Scenario Module (if applicable)

| Scenario | Key analysis |
|---|---|
| Anchor replacement | Co-tenancy cascade on inline tenants, dark-period rent, split vs single backfill |
| Large-block backfill | Mark-to-market, divisibility, concession NPV |
| Naming / signage rights | Value to tenant, exclusivity, restriction on future tenants |
| Heavy TI user (lab, kitchen, medical) | TI amortization, credit enhancement, restoration obligation |
| Sublease or assignment consent | Recapture NPV, profit sharing, lender consent, subtenant credit |
| Exclusive-use dispute | Clause reading, damages exposure, resolution options |
| Specialty conversion | Infrastructure cost, exit risk if tenant leaves, IRR crossover vs standard use |
| Ground lease reset | Improvement reversion, FMV reset method, leasehold financeability |

### Step 4: Positions

For each lever set opening, target, and walk-away, with the NER and NPV at each. Check that the walk-away package still clears the client's minimum NER or maximum occupancy cost.

### Step 5: Sequence and Script

Order the asks: lead with the issues that matter most to the counterparty, trade gives for gets, never give a lever without a return. Draft talking points and a written counter in term-sheet form.

### Step 6: Legal and Approval Flags

List items that need an attorney (lease form changes, guaranty, exclusives, SNDA), a lender (consent, SNDA, estoppel), or a CPA (straight-line rent, TI treatment). This skill does not give legal advice.

---

## Output Format

```markdown
# Lease Negotiation Plan
## Deal:
## Side:
## Status / last proposal:

### Interests and BATNA
| | Our side | Counterparty (estimated) |
|---|---|---|

### Lever Pricing
| Lever | Unit cost (NER) | Value to counterparty | Trade candidate? |
|---|---:|---|---|

### Positions
| Term | Opening | Target | Walk-away |
|---|---|---|---|
| NER at package | | | |

### Scenario Analysis (if any)
- ...

### Sequence and Talking Points
1. ...

### Draft Counter (term-sheet form)
- ...

### Flags for Attorney / Lender / CPA
- ...

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every give in the plan has a priced cost
- Walk-away package checked against the client's minimum economics
- Counterparty BATNA labeled as estimate with its evidence
- Existing rights of other tenants checked before offering exclusives, options, or expansion space
- Legal, lender, and tax items flagged, not decided

---

## Red Flags & Dealbreakers

- Offering an exclusive or ROFR that conflicts with another tenant's lease
- Concessions that exceed the tenant's credit support
- A walk-away that is below the owner's loan covenant or underwriting
- Termination or contraction right with a fee below unamortized costs
- Dual representation without disclosure

---

## When Data is Missing

- No comps: build positions from the client's own economics and label market claims as unknown
- No counterparty context: present two BATNA cases (strong, weak) and positions for each
- No lease form: list the clauses that must be reviewed before agreement

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Proposal history, comps, client economics, and counterparty context known |
| MEDIUM | Proposals and client economics known; market or counterparty partly estimated |
| LOW | Only one proposal and no market evidence |

---

## Related Knowledge Bases

- [Leasing Economics](knowledge/leasing-economics.md)
- [Risk Scoring Framework](knowledge/risk-scoring.md)

## Research Basis

- [Lease Negotiation Strategist Research](research/leasing/lease-negotiation-strategist-research.md)

## Source Lineage

Scenario modules adapted from `lease-negotiation-analyzer` in [mariourquia/cre-skills-plugin](https://github.com/mariourquia/cre-skills-plugin) (Copyright 2026 Mario Urquia, Apache License 2.0). Rewritten and generalized for this repository's skill format; see NOTICE.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
