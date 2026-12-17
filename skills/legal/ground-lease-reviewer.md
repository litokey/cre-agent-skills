---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Ground Lease Reviewer

Review a ground lease, or structure one, for a buyer of a leasehold, a fee owner leasing out land, or a party to a land sale-leaseback: term and rent mechanics, financeability for a leasehold lender, use and transfer rights, end-of-term outcome, and the effect on value and on any Section 1031 exchange.

---

## When to Use This Skill

Use this skill when the property being bought, financed, or sold sits on leased land, when an institutional owner (church, school, municipality) offers land on a ground lease instead of a sale, when a seller wants a land sale-leaseback, or when an existing ground lease is near an FMV rent reset or term threshold. Run it before the PSA due diligence period ends and before lender term sheets are signed.

---

## What You'll Need to Provide

- The ground lease and all amendments, memorandum of lease, and any recognition or estoppel agreements
- Party role: leasehold buyer, leasehold lender, fee owner (ground lessor), or both sides in a structuring exercise
- Planned use for each space and the business plan
- Financing plan: lender type, loan term, amortization, interest-only period
- Title commitment for both fee and leasehold, and any fee mortgage
- Whether a 1031 exchange depends on the leasehold
- Rent history and any reset notices

---

## Mission

Decide whether the ground lease supports the intended use, financing, hold period, and exit; quantify the rent and term risk; and list the amendments, estoppel statements, and consents needed before closing.

---

## Strategy

### Step 1: Abstract the Lease

Capture: parties, premises (legal description matches title), commencement, expiration, renewal options (tenant-controlled or not), rent schedule, reset dates and method, taxes and operating costs, use clause, alterations, assignment and subletting, mortgagee protections, casualty, condemnation, default and remedies, purchase options or ROFR, end-of-term reversion and demolition, estoppel obligations, and recording.

### Step 2: Term Tests

Compute remaining term with and without renewal options the tenant controls, and compare:

| Test | Requirement | Source |
|---|---|---|
| Planned loan | Lender's test (Freddie Mac MF: 10 / 20 / 30 years past maturity by loan type) | `knowledge/ground-lease-structures.md` section 2 |
| Planned hold and exit | Enough term left at exit for the next buyer's lender | Assumption: next buyer needs the lender test at their maturity |
| Section 1031 | 30+ years to run if the leasehold is replacement or relinquished property | Treas. Reg. 1.1031(a)-1(c)(2) |

### Step 3: Rent and Reset Risk

- Project ground rent for the full hold, including bumps, CPI, and resets
- For FMV resets: valuation basis (vacant and unencumbered vs as encumbered), use assumed, floor, cap, appraisal process
- Stress the reset: land value up 25% and 50% (assumption) and show leasehold DSCR after ground rent
- Ground rent coverage (NOI before ground rent / ground rent)

### Step 4: Financeability Checklist

Mark each item in `knowledge/ground-lease-structures.md` section 4 as present, partial, or missing, with the lease section number. For each partial or missing item, state the fix: lease amendment, landlord estoppel, or recognition agreement.

### Step 5: Use, Transfer, and Exit

- Use clause vs every planned use (event, food service, STR, residential, office)
- Assignment and change-of-control rules; consent standard
- Landlord ROFR or purchase option on the leasehold; tenant option on the fee
- Reversion, demolition, and surrender condition
- Institutional landlord approvals required for consents and amendments, with typical lead time (assumption unless stated)

### Step 6: Valuation Effect

Show leasehold value (NOI after ground rent over remaining term) against a fee-simple comparison, with the cap-rate spread labeled as an assumption unless appraiser comps are given. For a fee owner, show leased-fee value.

### Step 7: Issues List and Asks

Rank issues by severity and give the negotiation ask for each, plus the party who decides (counsel, lender, appraiser, CPA).

---

## Property Type Adaptations

| Asset on the leased land | Extra checks |
|---|---|
| Multifamily | Agency lender ground lease tests; residential tenant protections at expiry |
| Office, retail, industrial | Subtenant SNDAs from the ground lessor; percentage rent interplay |
| Event venue, kitchen, STR, hotel | Use clause names each use; liquor and food permits allowed on premises; noise and hours limits; lender appetite for operating-business collateral |
| Owner-occupied space | Lender occupancy rules on leasehold collateral; residence on leased land and homestead treatment |
| Former church or school land | Landlord's governing body approvals; deed or canonical restrictions on use; exemption ending and tax allocation |

---

## Output Format

```markdown
# Ground Lease Review
## Premises: | Role: | Remaining term (base / with options):

### Lease Abstract
| Term | Provision | Section | Comment |
|---|---|---|---|

### Term Tests
| Test | Required | Actual | Pass / fail | Source |
|---|---|---|---|---|

### Rent Projection and Reset Stress
| Year | Ground rent | Basis | NOI after ground rent | Leasehold DSCR | Assumptions |
|---|---|---|---|---|---|

### Financeability Checklist
| Protection | Present / partial / missing | Section | Fix |
|---|---|---|---|

### Use and Transfer
| Planned use or transfer | Allowed? | Consent needed | Issue |
|---|---|---|---|

### Issues and Asks
| Issue | Severity | Ask | Decider |
|---|---|---|---|

### Items for Attorney, Lender, Appraiser, CPA
-

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Remaining term computed both with and without tenant-controlled options
- Every lender test cited with its source date
- Reset basis stated and stressed
- Each financeability item mapped to a lease section or marked missing
- Every planned use checked against the use clause
- Valuation spreads and land-value growth labeled as assumptions
- No conclusion on enforceability; attorney items listed

---

## Red Flags & Dealbreakers

- Remaining term fails the planned lender's test
- Uncapped FMV reset on a vacant-and-unencumbered basis inside the hold
- Landlord can terminate without mortgagee notice and cure, or no new-lease right
- Consent needed to mortgage or to transfer at foreclosure
- Use clause excludes a planned income stream
- Fee mortgage senior to the lease with no non-disturbance
- Unrecorded lease
- Leasehold under 30 years when a 1031 exchange depends on it

---

## When Data is Missing

- Amendments missing: treat the base lease as incomplete and request a landlord estoppel listing all amendments
- Lender not chosen: test against Freddie Mac thresholds as a conservative proxy, labeled as such
- Land value unknown: show reset rent as a range at 5% and 6% of assumed land values, labeled

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Full lease with amendments, landlord estoppel, title for fee and leasehold, lender term sheet |
| MEDIUM | Lease without some amendments or estoppel; lender test assumed |
| LOW | Term sheet or summary only |

---

## Related Knowledge Bases

- [Ground Lease Structures](knowledge/ground-lease-structures.md)
- [Section 1031 Exchange Rules](knowledge/section-1031-exchange-rules.md)
- [Legal Checklist](knowledge/legal-checklist.md)
- [Lender Criteria](knowledge/lender-criteria.md)

## Research Basis

- [Ground Lease Reviewer Research](research/legal/ground-lease-reviewer-research.md)
- [Ground Lease Structures Research](research/legal/ground-lease-structures-research.md)

## Source Lineage

Original to this repository.

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
