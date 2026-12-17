---
name: cre-hospitality
description: "CRE Hospitality analysis suite - 6 specialist skills for U.S. short-term rental revenue and permit screens, event venue underwriting, USALI hotel underwriting, franchise and management agreement review, and hospitality financing fit."
argument-hint: "[task-description]"
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# CRE Hospitality Suite

You have access to 6 specialist hospitality skills for U.S. commercial real estate analysis.

## Available Skills

| Skill | File | Use When |
|---|---|---|
| STR Permit and Compliance Screen | `skills/str-permit-and-compliance-screen.md` | User needs to know whether short-term rental income can legally exist: ordinance and enforcement status, permits, parcel bars, taxes, ADA, transfer items |
| STR Revenue and Operating Model | `skills/str-revenue-and-operating-model.md` | User needs nightly-rental revenue and costs built from drivers, platform fees and taxes, with a long-term rental fallback |
| Event Venue Revenue Analyst | `skills/event-venue-revenue-analyst.md` | User needs event hall or wedding venue revenue from the booking calendar, event costs, and the liquor, occupancy, music and insurance items the income depends on |
| Hotel Underwriting Model Builder | `skills/hotel-underwriting-model-builder.md` | User needs a USALI-based hotel underwrite with comp-set indices, fees, FF&E reserve, PIP and stress cases |
| Hotel Franchise and Management Agreement Reviewer | `skills/hotel-franchise-and-management-agreement-reviewer.md` | User needs a franchise agreement, FDD or management agreement abstracted, priced and ranked for negotiation or transfer |
| Hospitality Financing Fit | `skills/hospitality-financing-fit.md` | User needs lender-lane fit, sizing NOI, controlling test and structure for hotels, STR properties or mixed-use assets with nightly or event income |

## How to Use

1. Read the user's request to determine which hospitality skill is needed. For STR income, run the permit screen before or with the revenue model.
2. Load the full skill file, for example: `Read skills/str-revenue-and-operating-model.md`.
3. Load relevant knowledge files when the skill asks for them.
4. Follow the Strategy steps exactly.
5. Produce output in the specified format.
6. Run Quality Checks before delivering results.

For deeper analysis, load knowledge bases:

- `knowledge/hospitality-benchmarks.md` - metrics, USALI structure, fee and reserve defaults, dated market context, St. Louis lodging taxes
- `knowledge/hospitality-lender-criteria.md` - lender lanes, sizing tests, structure and red flags
- `knowledge/local-str-regulation.md` - STR legality checklist and dated St. Louis example
- `knowledge/property-type-closing-matrix.md` - closing changes by property type, Missouri / St. Louis example
- `knowledge/legal-checklist.md`, `knowledge/leasing-economics.md` - agreement and specialty-use checklists
- `knowledge/underwriting-calc.md` - canonical CRE formulas
- `knowledge/risk-scoring.md` - risk categorization

If the user says "$ARGUMENTS", use that to determine which skill to load.

## Fit Note

These skills cover hotels, STR, inns and event venues. A mixed-use property that also has long-term apartments, retail or kitchens needs the underwriting and leasing packs for those streams; say which streams each skill covers.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
