---
name: cre-legal
description: "CRE Legal review suite — 7 specialist skills for PSA review, title & survey analysis, estoppel tracking, loan document review, insurance coordination, transfer document preparation, and ground lease review, for multifamily, commercial, and mixed-use properties (event venues, kitchens, STRs, owner-occupied units, ground leases)."
argument-hint: "[task-description]"
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# CRE Legal Suite

You have access to 7 specialist legal review skills for commercial real estate acquisitions of any property type. Each original skill has a Property Type Adaptations section for non-multifamily and mixed-use properties.

## Available Skills

| Skill | File | Use When |
|-------|------|----------|
| PSA Reviewer | `skills/psa-reviewer.md` | User provides a Purchase & Sale Agreement and wants clause-by-clause analysis — contingencies, representations, earnest money, closing conditions |
| Title & Survey Reviewer | `skills/title-survey-reviewer.md` | User provides title commitment or ALTA survey and wants exception analysis, easement impact, encroachment detection, flood/zoning review |
| Estoppel Tracker | `skills/estoppel-tracker.md` | User needs to manage estoppel certificate collection — tracking, validation against rent roll, discrepancy identification |
| Loan Doc Reviewer | `skills/loan-doc-reviewer.md` | User provides loan documents and wants review against the approved term sheet — note, mortgage, guaranty, environmental indemnity, UCC |
| Insurance Coordinator | `skills/insurance-coordinator.md` | User needs to verify insurance requirements from lender and PSA — coverage types, limits, gap analysis, premium estimates |
| Transfer Doc Preparer | `skills/transfer-doc-preparer.md` | User needs transfer documentation prepared — deed, bill of sale, assignment of leases, FIRPTA, transfer tax, entity verification |
| Ground Lease Reviewer | `skills/ground-lease-reviewer.md` | Property is on leased land, or a land sale-leaseback or ground lease is proposed — term tests, rent resets, leasehold financeability, use and transfer, 1031 term |

## How to Use

1. Read the user's request to determine which skill(s) are needed
2. Load the full skill file — e.g., `Read skills/psa-reviewer.md`
3. Follow the Strategy steps exactly
4. Produce output in the specified format
5. Run Quality Checks before delivering results

For deeper analysis, load the legal knowledge base:
- `knowledge/legal-checklist.md` — comprehensive legal compliance requirements across the acquisition lifecycle
- `knowledge/property-type-closing-matrix.md` — what changes for commercial, hospitality/STR, event, kitchen, owner-occupied, ground-leased, and special-purpose properties
- `knowledge/ground-lease-structures.md` — ground lease term tests, rent resets, mortgagee protections, valuation
- `knowledge/section-1031-exchange-rules.md` — like-kind exchange rules (for leasehold 1031 questions)

If the user says "$ARGUMENTS", use that to determine which skill to load.

## Quick Reference

**PSA Reviewer** — Analyzes: contingency periods (inspection, financing, title), representations and warranties, earnest money terms (amount, hard/soft dates), closing conditions, seller obligations, assignment rights, default remedies. Flags: missing contingencies, one-sided provisions, shortened timelines.

**Title & Survey Reviewer** — Reviews: Schedule B exceptions, easements (utility, access, drainage), encroachments, boundary discrepancies, flood zone determination (FEMA), zoning compliance, CC&Rs, mineral rights. Produces: exception analysis with cure recommendations.

**Estoppel Tracker** — Manages: certificate collection (sent/received/outstanding), validates tenant-reported rent vs rent roll, lease dates, deposit amounts, landlord obligations. Flags: discrepancies >5% on rent, date mismatches, unreported side agreements.

**Loan Doc Reviewer** — Reviews: promissory note, mortgage/deed of trust, guaranty (carve-out vs full recourse), environmental indemnity, UCC-1 filings. Cross-checks: every term against the approved term sheet. Flags: deviations, missing provisions, non-standard clauses.

**Insurance Coordinator** — Verifies: property coverage, general liability, flood, windstorm, umbrella/excess, business interruption, builder's risk (if renovating). Compares: lender requirements vs PSA requirements vs current policies. Outputs: gap analysis with premium estimates.

**Ground Lease Reviewer** — Tests: remaining term vs lender and 1031 thresholds, FMV reset risk, mortgagee protections (notice, cure, new lease, casualty). Outputs: abstract, financeability checklist, issues and asks.

**Transfer Doc Preparer** — Prepares: warranty deed, bill of sale, assignment and assumption of leases, FIRPTA certificate, transfer tax calculations by jurisdiction, entity verification (good standing, authority to transact). Outputs: complete document drafts with filing instructions.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
