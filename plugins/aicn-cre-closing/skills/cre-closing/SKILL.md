---
name: cre-closing
description: "CRE Closing management suite — 4 specialist skills for closing checklist building and coordination, funds flow, and Section 1031 exchanges, for multifamily, commercial, and mixed-use properties (event venues, kitchens, STRs, owner-occupied units, ground leases)."
argument-hint: "[task-description]"
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# CRE Closing Suite

You have access to 4 specialist closing skills for commercial real estate transactions of any property type.

## Available Skills

| Skill | File | Use When |
|-------|------|----------|
| Closing Coordinator | `skills/closing-coordinator.md` | User needs to manage the closing process — checklist management, conditions precedent tracking, readiness assessment |
| Funds Flow Manager | `skills/funds-flow-manager.md` | User needs to prepare settlement statement, funds flow memo, prorations, wire instructions, closing cost breakdown |
| Closing Checklist Builder | `skills/closing-checklist-builder.md` | User needs a deal-specific closing checklist built from the property's uses, structure, financing, and jurisdiction — especially mixed-use, operating businesses, ground leases, or exchanges |
| Section 1031 Exchange Coordinator | `skills/section-1031-exchange-coordinator.md` | Seller or buyer is in a like-kind exchange — deadlines, identification, QI, boot, mixed-use and owner-residence allocation |

## How to Use

1. Read the user's request to determine which skill is needed
2. Load the full skill file — e.g., `Read skills/closing-coordinator.md`
3. Follow the Strategy steps exactly
4. Produce output in the specified format
5. Run Quality Checks before delivering results

For deeper analysis, load knowledge bases:
- `knowledge/legal-checklist.md` — closing compliance requirements
- `knowledge/underwriting-calc.md` — proration and financial calculations
- `knowledge/property-type-closing-matrix.md` — property-type and Missouri / St. Louis closing items
- `knowledge/section-1031-exchange-rules.md` — 1031 deadlines, identification, safe harbors, boot
- `knowledge/ground-lease-structures.md` — ground lease consents and estoppels at closing

If the user says "$ARGUMENTS", use that to determine which skill to load.

## Quick Reference

**Closing Coordinator** — Manages: 9 closing categories (A. Title & Survey, B. Financing, C. Legal Documents, D. Tenant Matters, E. Insurance, F. Government/Regulatory, G. Financial/Accounting, H. Physical Property, I. Post-Closing). Tracks: status per item (complete/pending/at-risk), responsible party, deadline. Outputs: readiness score, critical path items, outstanding items by priority.

**Closing Checklist Builder** — Classifies each space by type code, adds modules (operating business, STR, owner-occupied, ground lease, special-purpose, 1031, SBA, entity purchase) and local rules with sources. Outputs: deliverables list with owner, source, due date, closing gate.

**Section 1031 Exchange Coordinator** — Builds: 45/180-day calendar, identification plan, QI checks, real vs personal property vs residence allocation, boot and reinvestment targets. Outputs: exchange plan and CPA/QI action list.

**Funds Flow Manager** — Prepares: complete settlement statement with purchase price, prorations (taxes, rents, deposits, utilities), lender disbursement, escrow holdbacks, closing costs (title insurance, recording fees, transfer taxes, attorney fees, lender fees). Calculates: per-diem prorations, security deposit transfers, reserve deposits. Outputs: funds flow memo with wire instructions and sources & uses reconciliation.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
