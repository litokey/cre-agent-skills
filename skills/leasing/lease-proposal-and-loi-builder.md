---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Lease Proposal and LOI Builder

Draft a lease proposal, request for proposal (RFP) response, or non-binding letter of intent for commercial space, from the landlord's or tenant's side, with the business terms set out clause by clause and a cover note explaining the strategy.

---

## When to Use This Skill

Use this skill when a deal is ready to be put on paper: a landlord answering a tenant inquiry or RFP, a tenant representative issuing an RFP or LOI to several buildings, or either side countering. Use `net-effective-rent-comparator` first if the economics are still being chosen.

---

## What You'll Need to Provide

- Side: landlord or tenant
- Parties (business names), property and premises, measured area and measurement standard
- Business terms: term, commencement and rent commencement, base rent and escalations, free rent, expense structure, TI or landlord work, security deposit or guaranty
- Use clause and any exclusive requested
- Options requested or offered
- Parking, signage, access hours, utilities
- Contingencies: permits, financing, landlord lender approval, zoning
- Deadline for response and broker information

---

## Mission

Produce a clean, complete term document that leaves no material business term ambiguous, so the lease draft that follows reflects the deal and the attorney is not discovering business points late.

---

## Strategy

### Step 1: Term Checklist

Confirm a position on every item below; mark "to be discussed" rather than omitting:

premises and area basis, term, delivery condition, early access, commencement and rent commencement, base rent and escalations, free rent (gross or net), operating expenses and taxes (structure, base year, caps, exclusions), utilities, TI / landlord work and allowance deadline, use and exclusives, assignment and subletting, options (renewal, expansion, ROFO / ROFR, termination), security deposit / guaranty / letter of credit, parking, signage, hours and access, HVAC after hours, insurance, holdover, brokers and commissions, contingencies, confidentiality, non-binding statement, expiration of the proposal.

### Step 2: Side-Specific Defaults

| Item | Landlord-side default | Tenant-side default |
|---|---|---|
| Expense caps | Controllable only, cumulative | All expenses, non-cumulative |
| TI deadline | 12 months, forfeited if unused | Long deadline, unused credit to rent |
| Assignment | Consent, recapture right | Permitted transfers to affiliates and successors |
| Options | FMV, personal to tenant | Fixed or capped rent, transferable |
| Guaranty | Personal or parent guaranty | None or burn-down |

Adjust defaults to market evidence and the user's priorities; label each default the user did not choose.

### Step 3: Economics Check

Run the proposed terms through `net-effective-rent-comparator` and show NER and NPV in the cover note.

### Step 4: Binding vs Non-Binding

State clearly that the document is non-binding except for named provisions (confidentiality, exclusivity period if any). Flag that whether an LOI binds depends on its wording and state law; the attorney should confirm the language.

### Step 5: Cover Note

Short note: what the proposal optimizes, where there is room, the response deadline, and next steps.

---

## Output Format

```markdown
# [Lease Proposal | Letter of Intent]
## From / To:
## Property / Premises:
## Date / Response deadline:

| Term | Proposed |
|---|---|
| Premises / area | |
| Term | |
| ... | |

Non-binding statement: ...

---

## Cover Note (internal)
- Economics: NER / NPV
- Where we can move:
- Open items for attorney:

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every checklist item has a position or "to be discussed"
- Free rent states gross or net
- TI allowance has a deadline and unused-allowance rule
- Options and exclusives checked against other tenants' rights
- Non-binding language present and flagged for attorney review
- Assumed defaults labeled

---

## Red Flags & Dealbreakers

- Exclusive use that conflicts with an existing lease
- Proposal binding by accident (no non-binding statement, or performance started)
- Rent commencement tied to an undefined "substantial completion"
- Tenant guaranty or security not sized to the landlord's unamortized cost
- Use clause that the zoning or permits do not allow

---

## When Data is Missing

- Area not measured: state area as approximate and subject to measurement standard
- Expense estimates missing: state structure and leave numbers to be confirmed
- Lender approval unknown: add a landlord-lender approval contingency

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | All business terms and side priorities provided |
| MEDIUM | Core economics provided; several defaults assumed |
| LOW | Only rent and term provided |

---

## Related Knowledge Bases

- [Leasing Economics](knowledge/leasing-economics.md)

## Research Basis

- [Lease Proposal and LOI Builder Research](research/leasing/lease-proposal-and-loi-builder-research.md)

## Source Lineage

Structure informed by `loi-offer-builder` and `lease-document-factory` in [mariourquia/cre-skills-plugin](https://github.com/mariourquia/cre-skills-plugin) (Copyright 2026 Mario Urquia, Apache License 2.0), redirected from acquisition LOIs to space leasing and rewritten for this repository's skill format; see NOTICE.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
