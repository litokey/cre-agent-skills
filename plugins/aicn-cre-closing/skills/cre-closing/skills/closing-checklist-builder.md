---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Closing Checklist Builder

Build a deal-specific closing checklist from the property's actual uses, deal structure, financing, and jurisdiction: one line per deliverable with owner, source, and due date. Covers single-type and mixed-use properties, including operating businesses inside real estate (event venues, kitchens, STRs, hotels), owner-occupied units, ground leases, and Section 1031 exchanges.

---

## When to Use This Skill

Use this skill right after the PSA is signed, or when a deal changes shape (new financing, an exchange added, a ground lease discovered), to generate the list of everything that must exist at closing. Hand the result to the Closing Coordinator, which tracks status and readiness. Use the Closing Coordinator alone when a checklist already exists.

---

## What You'll Need to Provide

- Property address, jurisdiction (state, county, city), and parcels
- Every space and its use: residential lease, commercial lease, STR, event venue, kitchen, owner's residence, vacant
- Deal structure: asset purchase, entity purchase, sale of an operating business with the real estate, assignment of PSA
- Financing: lender type (agency, bank, SBA, CMBS, private, seller), or all cash
- Whether either party is doing a 1031 exchange
- Whether any land is ground leased
- PSA deliverables section and closing conditions
- Licenses and permits held by the seller or its operating entity
- Any tax incentive (abatement, TIF, historic credits) on the parcel

---

## Mission

Produce a complete, deal-specific closing deliverables list, with each item tied to its source (PSA section, lender requirement, statute, or local rule with access date), so nothing that a multifamily-default checklist would miss is left off.

---

## Strategy

### Step 1: Classify the Property

Assign each space a type code from `knowledge/property-type-closing-matrix.md` section 1 (MF, COM, HOS, EVT, KIT, OO, GL, SP). A mixed-use property gets every code that applies.

### Step 2: Start From the Base Checklist

Load the nine categories in the Closing Coordinator (PSA conditions, title and survey, environmental, financing, legal documents, estoppels, insurance, prorations, funds). Drop the items that do not apply and note why.

### Step 3: Add Modules by Type Code

For each code present, add the rows from the matrix section 2. At minimum:

- **HOS / EVT / KIT (operating business):** bill of sale and equipment schedule; assignment of booking contracts, advance deposits, gift cards, platform listings, website, phone numbers, trade name; employee transition (WARN or state rules if applicable; counsel); new liquor license applications (non-transferable in Missouri, RSMo 311.250) and interim plan; food permits; sales and lodging tax registration; sales tax no-tax-due certificate or holdback (Missouri RSMo 144.150); business income insurance; vendor contracts (linen, catering, waste, grease, hood cleaning)
- **STR:** permit status and transferability under local rules with access date; platform account transfer or relisting; lodging tax account; guest bookings after closing
- **OO:** occupancy arrangement if the seller stays after closing; lender owner-occupancy certification; homestead or residential classification change; utility split
- **GL:** ground lessor estoppel, consent to assignment, leasehold title policy, memorandum of lease, recognition agreement for the lender (see Ground Lease Reviewer)
- **SP:** change-of-use and occupancy permits; release or acceptance of deed restrictions; historic designation approvals; tax-exempt status ending and proration
- **COM:** tenant estoppels and SNDAs, CAM reconciliation, TI/LC credits

### Step 4: Add Structure Modules

- **1031 exchange (either party):** exchange agreement, QI assignment of PSA, notice to counterparty, settlement statement showing QI funding, identification deadlines (see Section 1031 Exchange Coordinator)
- **Entity purchase:** membership interest assignment, entity records, title non-imputation endorsement, prior tax liabilities
- **SBA financing:** lender's SBA closing checklist; owner-occupancy test (51% existing, 60% new construction; confirm with lender)
- **Seller financing:** note, deed of trust or mortgage, intercreditor if there is senior debt

### Step 5: Add Jurisdiction Items

List each local requirement with source and access date: transfer tax or certificate of value, recording format, rental or occupancy permit at transfer, deed form, notary rules. For Missouri and the City of St. Louis use matrix section 3 as the starting list and verify each item.

### Step 6: Assign Owners and Dates

Each line gets: responsible party, source, due date counted back from closing, dependency, and whether it gates closing (closing condition) or can be post-closing.

---

## Output Format

```markdown
# Closing Checklist
## Property: | Type codes: | Structure: | Financing: | Jurisdiction: | Target closing:

### Checklist
| # | Category | Deliverable | Why (PSA section / lender / statute / local rule) | Owner | Due | Gates closing? | Status |
|---|---|---|---|---|---|---|---|

### Items Removed From the Base Checklist
| Item | Reason |
|---|---|

### Licenses and Permits
| License / permit | Holder now | Transferable? | Buyer action | Lead time | Source / access date |
|---|---|---|---|---|---|

### Operating Business Transfer (if any)
| Asset or contract | Transfer method | Consent needed | Value or proration |
|---|---|---|---|

### Items for Attorney, CPA, Lender, Insurer
-

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every space has a type code; every code's module is present
- Every local rule has a source and access date
- Every license and permit is checked for transferability
- Business assets and advance deposits have a transfer and proration line
- 1031 and ground lease modules included whenever either applies
- Each item has an owner and a due date
- Assumptions labeled; attorney and CPA items listed

---

## Red Flags & Dealbreakers

- Operating income in the underwriting with no plan to get licenses and permits in the buyer's name by closing
- Advance deposits collected by the seller for events or stays after closing with no credit to the buyer
- No sales tax clearance or holdback on purchase of a business with taxable sales
- STR income relied on while permit status is unclear
- Ground lessor consent required and not requested
- Exchange party with no QI engaged before closing

---

## When Data is Missing

- Uses unknown: classify from the rent roll and operating statements; mark as assumed
- PSA not provided: use the base checklist and mark the PSA source column "to confirm"
- Jurisdiction rules not verified: list the item as "verify with title company or counsel"

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | PSA, lender checklist, license list, and verified local rules |
| MEDIUM | PSA and uses known; lender or local rules partly assumed |
| LOW | Deal summary only |

---

## Related Knowledge Bases

- [Property-Type Closing Matrix](knowledge/property-type-closing-matrix.md)
- [Legal Checklist](knowledge/legal-checklist.md)
- [Section 1031 Exchange Rules](knowledge/section-1031-exchange-rules.md)
- [Ground Lease Structures](knowledge/ground-lease-structures.md)

## Research Basis

- [Closing Checklist Builder Research](research/closing/closing-checklist-builder-research.md)
- [Property-Type Closing Matrix Research](research/closing/property-type-closing-matrix-research.md)

## Source Lineage

Original to this repository. Extends the nine-category checklist in `skills/closing/closing-coordinator.md`.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
