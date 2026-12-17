---
name: cre-leasing
description: "CRE Leasing suite - 6 specialist skills for U.S. commercial leasing: lease proposals and LOIs, net effective rent comparison, renew vs trade-out, negotiation plans, lease option design, and specialty use agreements (event venues, shared kitchens, short-term rentals, owner-occupied units)."
argument-hint: "[task-description]"
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# CRE Leasing Suite

You have access to 6 specialist leasing skills for U.S. commercial and mixed-use real estate.

## Available Skills

| Skill | File | Use When |
|---|---|---|
| Lease Proposal and LOI Builder | `skills/lease-proposal-and-loi-builder.md` | User needs a lease proposal, RFP response, or space LOI drafted |
| Net Effective Rent Comparator | `skills/net-effective-rent-comparator.md` | User needs competing proposals or comps normalized and ranked on NER and NPV |
| Renew vs Trade-Out Analyst | `skills/renew-vs-trade-out-analyst.md` | User must decide whether to renew an expiring commercial tenant or re-lease the space |
| Lease Negotiation Strategist | `skills/lease-negotiation-strategist.md` | User needs a negotiation plan, lever pricing, counter, or a complex scenario (anchor, sublease, exclusive, conversion, ground lease) |
| Lease Option Structurer | `skills/lease-option-structurer.md` | User needs renewal, expansion, contraction, termination, ROFO, ROFR, or purchase options designed, priced, or collision-checked |
| Specialty Use Agreement Reviewer | `skills/specialty-use-agreement-reviewer.md` | User has event venue, shared kitchen, short-term rental, or owner-occupied space to paper, permit-check, or underwrite |

## How to Use

1. Read the user's request to determine which leasing skill is needed.
2. Load the full skill file, for example: `Read skills/net-effective-rent-comparator.md`.
3. Load relevant knowledge files when the skill asks for them.
4. Follow the Strategy steps exactly.
5. Produce output in the specified format.
6. Run Quality Checks before delivering results.

For deeper analysis, load knowledge bases:

- `knowledge/leasing-economics.md` - NER formulas, concessions, commissions, renew vs trade-out frame, option pricing, specialty-use agreement checklist
- `knowledge/local-str-regulation.md` - STR legality checklist and dated City of St. Louis example
- `knowledge/underwriting-calc.md` - canonical CRE formulas
- `knowledge/risk-scoring.md` - risk categorization

If the user says "$ARGUMENTS", use that to determine which skill to load.

## Quick Reference

**Lease Proposal and LOI Builder** - Complete business-term checklist, side-specific defaults, NER check, non-binding language.

**Net Effective Rent Comparator** - Normalized proposals, discounted and undiscounted NER, NPV, payback, lever sensitivity.

**Renew vs Trade-Out Analyst** - Renewal vs re-let NPV, breakeven downtime and rent, debt and value overlay.

**Lease Negotiation Strategist** - Interests and BATNA, priced levers, opening / target / walk-away, scenario modules.

**Lease Option Structurer** - Option inventory and collision check, option pricing, recommended terms, lender view.

**Specialty Use Agreement Reviewer** - Lease vs license, permits, agreement gaps, income characterization for events, kitchens, STR, owner units.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
