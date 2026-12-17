---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Renew vs Trade-Out Analyst

Decide whether to renew an expiring commercial tenant or let the space roll and re-lease it, with an NPV comparison, breakeven downtime, and a recommended negotiating range.

---

## When to Use This Skill

Use this skill for one expiring commercial tenant or suite: a below-market tenant near expiry, a prospect for occupied space, a tenant asking for renewal concessions, or a lender asking about rollover. For portfolio-wide rollover use the office or retail rollover skills; for multifamily renewals use `renewal-decision-analyst`.

This skill analyzes businesses and spaces. It does not score named individuals, and every output is a recommendation for the owner's decision.

---

## What You'll Need to Provide

- Property type, lease type (NNN, modified gross, gross), suite area
- In-place rent, escalations, expiration date, remaining options and notice dates
- Market rent, TI, free rent, and LC for new and renewal deals, or permission to use labeled assumptions
- Expected downtime if the tenant leaves, or submarket vacancy and absorption
- Carrying cost of vacant space: opex not recovered, taxes, insurance, utilities, security
- Tenant credit context, any co-tenancy or ROFO rights tied to the space
- Sale or refinance timing and DSCR covenant if within 24 months

---

## Mission

Compare the two paths on cash and value, not on face rent, and tell the owner how much downtime or concession it takes for the answer to flip.

---

## Strategy

### Step 1: Current Lease Snapshot

Rent vs market ($ and %), remaining term, options and notice deadlines, unamortized TI and LC, whether the tenant's build-out is reusable.

### Step 2: Classify the Space

| Factor | Pushes toward renewal | Pushes toward trade-out |
|---|---|---|
| Market | Soft, long downtime | Tight, short downtime |
| Lease type | Gross (landlord carries opex when vacant) | NNN |
| Space | Single-tenant building, specialized build-out, anchor | Inline, second-generation, divisible |
| Tenant | Strong credit, sticky use | Weak credit, delinquent, below-market and unwilling to move |
| Capital timing | Sale or refi soon (WALT and occupancy matter) | Long hold |

### Step 3: Model Renewal

Renewal rent range from in-place (floor) to market (ceiling), renewal TI, renewal LC (often reduced; check the listing agreement), any free rent. Compute NPV and discounted NER per `knowledge/leasing-economics.md`.

### Step 4: Model Trade-Out

Downtime, make-ready, new TI, new LC, free rent, then market rent. Add carry during downtime. Compute NPV on the same horizon and discount rate.

### Step 5: Breakeven and Probability

- Breakeven downtime in months
- Breakeven renewal rent (lowest renewal rent at which renewal still wins)
- If renewal probability is uncertain, probability-weight the two paths and say what the weights rest on

### Step 6: Value and Capital Overlay

- Cap rate effect of credit change
- DSCR during downtime if debt is in place
- Effect on sale timing or refinance sizing

### Step 7: Recommendation

Recommend renew, trade out, or blend-and-extend, with an opening, target, and walk-away renewal rent and concession package. Mark it as a recommendation for owner decision.

---

## Output Format

```markdown
# Renew vs Trade-Out Analysis
## Property / Suite:
## Tenant (business):
## Expiration and notice dates:

### Current Lease
| Item | Value |
|---|---|

### Scenario Comparison
| Metric | Renewal | Trade-Out |
|---|---:|---:|
| Rent (yr 1) | | |
| TI / LC / free rent | | |
| Downtime (months) | 0 | |
| Carry during downtime | 0 | |
| Lease NPV | | |
| Discounted NER | | |

### Breakevens
- Downtime breakeven:
- Renewal rent breakeven:

### Value and Debt Effects
- ...

### Recommendation (for owner decision)
- Path:
- Opening / target / walk-away:

### Assumptions Used
- ...

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Same discount rate and horizon on both paths
- Carry during downtime included, with lease-type logic applied
- Capital needed either way excluded from both sides
- Option notice dates checked before recommending timing
- Co-tenancy and ROFO rights tied to the space checked
- Every assumed number labeled

---

## Red Flags & Dealbreakers

- Trade-out wins only with downtime shorter than the submarket's recent evidence
- Single-tenant building modeled with partial vacancy carry
- Renewal assumed because the tenant is in place, with no evidence
- Loan maturity or DSCR test falls inside the downtime window
- Anchor or co-tenancy-linked space treated as routine inline space

---

## When Data is Missing

- No market TI / LC / downtime: use labeled ranges from `knowledge/leasing-economics.md` and the office, retail, or industrial benchmark files, and show the breakeven so the user can judge
- No tenant credit: treat credit as neutral and say so
- No carry data: estimate from the operating statement and label

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Lease abstract, local comps for rent / TI / downtime, carry from actual operating statement |
| MEDIUM | Lease terms known, market terms partly assumed |
| LOW | Headline rent only, market terms and downtime assumed |

---

## Related Knowledge Bases

- [Leasing Economics](knowledge/leasing-economics.md)
- [Underwriting Calculations](knowledge/underwriting-calc.md)
- [Risk Scoring Framework](knowledge/risk-scoring.md)

## Research Basis

- [Renew vs Trade-Out Analyst Research](research/leasing/renew-vs-trade-out-analyst-research.md)

## Source Lineage

Adapted from `lease-trade-out-analyzer` in [mariourquia/cre-skills-plugin](https://github.com/mariourquia/cre-skills-plugin) (Copyright 2026 Mario Urquia, Apache License 2.0). Condensed and rewritten for this repository's skill format; see NOTICE.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
