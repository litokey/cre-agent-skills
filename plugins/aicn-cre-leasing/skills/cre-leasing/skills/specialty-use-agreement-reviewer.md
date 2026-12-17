---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Specialty Use Agreement Reviewer

Review or structure occupancy agreements for uses that a standard commercial lease does not fit: event venue rentals, ghost or shared commercial kitchens, short-term rental units, and owner-occupied units inside an income property.

---

## When to Use This Skill

Use this skill for mixed-use and adaptive-reuse assets whose income comes from short-term or shared occupancy: an event hall rented by the day, a kitchen licensed to delivery brands by the slot, STR units, or a building where the owner lives in one unit. Also use it before underwriting that income, because permit status and agreement form decide whether the income exists.

---

## What You'll Need to Provide

- Property address, zoning, and the use for each space
- The agreement form in use or proposed (license, facility use agreement, lease, booking terms, management agreement)
- Permits held or pending: occupancy, food / health, liquor, STR, fire-code capacity
- Insurance program and requirements imposed on users
- Operating history: bookings, rates, slot fees, occupancy, cancellations
- Any tax abatement, TIF, historic tax credit, or financing covenant on the property
- Lender or investor requirements on use

---

## Mission

Confirm that each specialty income stream is legal, papered in a form that protects the owner, insured, and correctly characterized for underwriting and lending, and flag what needs an attorney, insurer, CPA, or regulator.

---

## Strategy

### Step 1: Classify Each Arrangement

For each space decide: lease, license, facility use agreement, management agreement, or owner use. Note that the label in the document does not control; substance and state law do. Flag the classification question for an attorney, and note the consequences (eviction vs removal remedy, landlord-tenant statute coverage, lender treatment of income).

### Step 2: Permit and Use Check

| Use | Check |
|---|---|
| Event venue | Zoning allows assembly use; certificate of occupancy and posted capacity; liquor licensing (venue license vs caterer's license vs temporary event permit); noise and hours rules; parking |
| Ghost / shared kitchen | Who holds the food permit (owner-operator vs each brand); hood, fire suppression, grease trap; delivery traffic and loading; utility metering |
| STR unit | Local STR permit or registration, minimum stay, cap on units, event-use prohibition, required safety equipment, taxes; exclusions for parcels with tax abatement or TIF |
| Owner-occupied unit | Lender owner-occupancy rules, tax classification, separation of utilities and access |

Record the source and date of every permit fact. Local rules change and can be under court challenge; verify currency.

For any STR unit, name the governing local STR ordinance (number or code section) and state, with source and date: whether new permits are being issued, any ban on parties or events in STRs, any bar on permits for parcels with TIF or tax abatement, and any pending court challenge or injunction. If you cannot look these up, write "STR ordinance not verified" in the Arrangement Map and make it a Critical item in the Risk Register. Where STR units share a site with an event venue, flag the event-ban conflict for an attorney.

### Step 3: Agreement Terms Review

Event venue: rental period and setup/teardown, capacity, deposit and damage, cancellation and force majeure, indemnity (both directions), event and liquor liability insurance with owner as additional insured, vendor requirements, security, noise and end time, ADA, decorations and fire rules.

Kitchen: term or slot schedule, exclusive vs shared hours, equipment ownership and landlord lien, maintenance split (hood cleaning, grease trap, pest control), utilities, health inspection responsibility, insurance and indemnity, signage and pickup area, removal on default.

STR: booking terms, house rules, occupancy limit, no-party rule where required, 24/7 contact, tax collection (platform vs operator), damage protection, neighbor complaint process.

### Step 4: Income Characterization

- Separate contracted income (term leases, master leases) from transactional income (bookings, slots)
- Show seasonality and cancellation rates
- Show which streams a lender is likely to treat as business income rather than real estate rent; flag for lender confirmation
- Label every rate, occupancy, and booking assumption

### Step 5: Risk Register and Actions

List each gap with owner, consequence, and fix: missing permit, wrong agreement form, insurance gap, use conflict between spaces (for example, STR guests and late-night events in the same building), tax-incentive conflict.

---

## Output Format

```markdown
# Specialty Use Agreement Review
## Property:
## Spaces reviewed:

### Arrangement Map
| Space | Use | Agreement form | Lease or license (attorney to confirm) | Permit status | Source / date |
|---|---|---|---|---|---|

### Agreement Gaps
| Space | Clause / issue | Risk | Recommended fix |
|---|---|---|---|

### Income Characterization
| Stream | Contracted or transactional | Basis | Lender view (to confirm) | Assumptions |
|---|---|---|---|---|

### Annual Economics per Space
| Space | Annual fee or revenue (gross) | Landlord-paid costs / yr | Annual net to owner | Assumptions |
|---|---|---|---|---|

### Risk Register
| Issue | Severity | Owner | Action | Needs attorney / insurer / CPA / regulator |
|---|---|---|---|---|

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every space has a stated agreement form and permit status with source and date
- Lease-vs-license question flagged for attorney, not decided
- Insurance requirements checked against each use
- Use conflicts between spaces checked
- Tax-incentive and financing covenants checked against STR and event use
- All income assumptions labeled
- Annual gross and net-of-landlord-cost figures stated for each fee-paying space
- STR ordinance named with source and date, or marked not verified

---

## Red Flags & Dealbreakers

- STR income underwritten while the local permit is unavailable, paused, or barred for the parcel
- Event use without assembly occupancy approval or liquor coverage
- Kitchen brands operating under the owner's food permit without an agreement allocating responsibility
- Specialty use papered on a standard office or retail lease form
- Owner-occupied unit counted as rental income

---

## When Data is Missing

- Permit status unknown: treat that income as unproven and show underwriting with and without it
- Agreement not provided: list the required clauses and treat the stream as unpapered
- Operating history missing: use labeled assumptions and set confidence LOW

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Agreements, permits with dates, insurance certificates, 12+ months of operating history |
| MEDIUM | Agreements and permits known; operating history partial |
| LOW | Proposed use only, no agreements or permits |

---

## Related Knowledge Bases

- [Leasing Economics](knowledge/leasing-economics.md)
- [Local STR Regulation](knowledge/local-str-regulation.md)
- [Risk Scoring Framework](knowledge/risk-scoring.md)

## Research Basis

- [Specialty Use Agreement Reviewer Research](research/leasing/specialty-use-agreement-reviewer-research.md)

## Source Lineage

Original to this repository. The kitchen and event-venue checks extend the specialty-conversion and tenant-event themes in [mariourquia/cre-skills-plugin](https://github.com/mariourquia/cre-skills-plugin) (Copyright 2026 Mario Urquia, Apache License 2.0); see NOTICE.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
