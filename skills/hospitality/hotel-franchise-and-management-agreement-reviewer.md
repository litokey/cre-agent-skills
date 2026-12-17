---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Hotel Franchise and Management Agreement Reviewer

Review a hotel franchise (license) agreement, its Franchise Disclosure Document, and a hotel management agreement for the terms that move value: fees, term and termination, liquidated damages, PIP and brand standards, transfer on sale, territorial protection, and the lender's rights.

---

## When to Use This Skill

Use this skill when buying a branded or managed hotel, rebranding, changing managers, signing a new franchise, or refinancing a hotel whose lender will need the franchisor's and manager's cooperation.

Fees found here feed [Hotel Underwriting Model Builder](skills/hospitality/hotel-underwriting-model-builder.md). Lender asks (comfort letter, subordination) are tested in [Hospitality Financing Fit](skills/hospitality/hospitality-financing-fit.md). Purchase agreement terms that allocate franchise risk between buyer and seller are in [PSA Reviewer](skills/legal/psa-reviewer.md).

Not legal advice. Franchise and management agreements are long, negotiated and state-law dependent; counsel reviews before signing or closing.

---

## What You'll Need to Provide

- Franchise agreement with all amendments, the brand's current FDD (or at least Items 5, 6, 7, 11, 12, 17, 19 and 21), and any PIP
- Management agreement with amendments, and the latest annual budget and operator reports
- For an acquisition: franchisor's change-of-ownership application terms, and whether the seller's agreement terminates at closing
- Existing loan's comfort letter or SNDA with the franchisor or manager, if any
- Hotel P&L for fee checks

---

## Mission

Produce a term-by-term abstract with the dollar effect of each fee, a list of exit costs and triggers, a transfer plan for the sale or refinance, and a negotiation list ranked by value.

---

## Strategy

### Step 1: Abstract the Franchise Economics

- Initial and application fees (FDD Item 5) and every ongoing fee (FDD Item 6: royalty, marketing or program fee, reservation, loyalty, technology, training, PIP inspection, transfer fees), each as a formula and as a dollar amount on the current P&L
- Total franchise cost as a percent of rooms revenue. Cross-check: HVS's 2014 guide put the median at about 11.8% of rooms revenue, with full-service above and extended-stay below. Dated; the FDD controls.
- Any Item 19 financial performance representation, with its basis and admonition. Absence of Item 19 means the brand made no performance claims in the FDD.
- Franchisor financial statements (Item 21) for brand stability

### Step 2: Term, Termination and Liquidated Damages

- Term and any franchisor or franchisee early-termination windows tied to performance or time
- Liquidated damages on early termination, usually a multiple of average fees; who owes them on a sale; and whether a personal guaranty backs them (JMBM / Hospitality Net handbook, 2012)
- Cross-default with the loan and with other franchised hotels

### Step 3: Transfer on Sale

- Franchises do not move with the property. The buyer applies to the franchisor, which takes weeks, and should sign a new franchise agreement before closing (JMBM / Hospitality Net, 2012).
- Change-of-ownership PIP: scope, cost, completion deadline. Negotiate time and scope before the PSA goes hard.
- Seller's termination fee waived only if the buyer signs; get the waiver in writing before closing.

### Step 4: Area of Protection and Brand Standards

- Territorial restriction: radius, which brands it covers, carve-outs for affiliated brands and conversions
- Brand standard changes the franchisor can impose without a cap

### Step 5: Management Agreement

- Base fee: typically 2%-4% of total revenue, 3% most common; incentive fee typically 10%-20% of cash flow above an owner return threshold of 8%-12% (HVS, April 2024)
- Term, renewal, owner termination on sale, termination without cause, and termination fees
- Performance test: GOP or RevPAR-index test, cure rights, and whether the manager can cure by paying
- Budget approval rights, owner approval thresholds, centralized service charges and cost allocations
- Key money and its burn-off
- Subordination of fees to debt and non-disturbance

### Step 6: Lender Requirements

- Comfort letter or tri-party agreement letting the lender cure defaults and keep the flag on foreclosure
- Subordination and attornment from the manager
- Cash-management fit: franchise and management fees placed in the payment waterfall

### Step 7: Rank Issues and Price Them

For each issue: annual cost or one-time cost, probability, and the ask.

---

## Output Format

```markdown
# Hotel Franchise and Management Agreement Review
## Hotel / Brand / Manager:
## Transaction: ACQUISITION | REFINANCE | REBRAND | MANAGER CHANGE

### Franchise Fees
| Fee | Formula | FDD item | Annual $ on current P&L | % rooms revenue |
| Total franchise cost | | | | |

### Franchise Term and Exit
| Item | Term | Cost / trigger |

### Transfer Plan (acquisition)
| Step | Owner | Deadline | Status |

### Management Agreement
| Item | Term | Market check | Issue |

### Lender Items
| Item | Status |

### Issues Ranked
| Rank | Issue | $ effect | Ask | Counsel needed |

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Every fee shown as formula and dollars, tied to an FDD item or agreement section
- Liquidated damages computed with the agreement's formula, and the payer on a sale named
- Buyer's new franchise agreement and PIP addressed before the PSA hard date
- Management fees compared with HVS ranges and the date stated
- Termination on sale and without cause checked in the management agreement
- Lender comfort letter and subordination addressed
- Not-advice line; counsel named for every legal interpretation

---

## When Data is Missing

- No FDD: request it; the FTC Franchise Rule (16 CFR 436.5) requires it to list initial and other fees
- No PIP: the acquisition basis is incomplete; flag it as a gating item
- Only a summary of the management agreement: abstract what is there and list the sections to request

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Full agreements, amendments, current FDD, PIP and P&L |
| MEDIUM | Agreements without all amendments, or FDD older than a year |
| LOW | Term sheet or broker summary only |

---

## Related Knowledge Bases

- [Hospitality Benchmarks](knowledge/hospitality-benchmarks.md)
- [Hospitality Lender Criteria](knowledge/hospitality-lender-criteria.md)
- [Legal Checklist](knowledge/legal-checklist.md)

## Research Basis

- [Hotel Franchise and Management Agreement Reviewer Research](research/hospitality/hotel-franchise-and-management-agreement-reviewer-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
