# Eval hosp-01: Select-Service Hotel Acquisition

Property type: hotel (branded select-service, owner-operated by seller)
Skills under test: `skills/hospitality/hotel-underwriting-model-builder.md`, `skills/hospitality/hospitality-financing-fit.md`, `knowledge/hospitality-benchmarks.md`, `knowledge/hospitality-lender-criteria.md`

A generic, invented hotel. Every number is an assumption [A].

## Prompt

Paste the skill files, then this:

> We are buying a 100-key branded select-service hotel. The seller self-manages. Underwrite year 1 NOI the way a lender would, value it on price, give price and all-in basis per key, and size the requested loan (DSCR and debt yield). Stress RevPAR down 15% and report flow-through. Then tell me which lender lanes fit and what structure to expect, and what has to happen with the brand before closing.

## Inputs

| Item | Value |
|---|---|
| Keys | 100, open 365 days [A] |
| Trailing 12 months occupancy | 72% [A] |
| Trailing 12 months ADR | $135 [A] |
| Other revenue (parking, market, meeting) | 4% of rooms revenue [A] |
| Rooms departmental expense | 25% of rooms revenue (variable) [A] |
| Other departmental expense | 60% of other revenue (variable) [A] |
| Undistributed expenses | 24% of total revenue; about 70% is fixed and 30% varies with revenue [A] |
| Franchise fees (royalty, program, loyalty) | 11% of rooms revenue, shown by the seller as one line [A] |
| Property taxes | $180,000 (already at post-sale reassessment) [A] |
| Insurance | $95,000 [A] |
| Management fee | None on the seller's P&L (owner-operated) [A] |
| FF&E reserve | None on the seller's P&L [A] |
| Competitive set (trailing 12 months) | Occupancy index 104, ADR index 96, RevPAR index 100 [A] |
| Purchase price | $11,000,000 [A] |
| Brand change-of-ownership PIP | $1,500,000, rooms out of service in phases [A] |
| Franchise | Seller's franchise agreement ends at sale; buyer has applied but not signed a new agreement [A] |
| Requested loan | $7,150,000, 7.50% fixed, 25-year amortization [A] |
| Seasonality | Q1 revenue about 60% of Q3 revenue [A] |

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Operating figures and ratios | as listed | Invented for the eval |
| A2 | Management fee to add | 3% of total revenue | Repo default (HVS 2%-4%, 3% most common); lender minimum 3%-5% of EGI |
| A3 | FF&E reserve to add | 4% of total revenue | Common hotel loan-document assumption |
| A4 | Stress | RevPAR -15% through occupancy and ADR; other revenue stays at 4% of rooms | Test case |
| A5 | Deal terms | as listed | Invented |

## Sources

- Fee and reserve defaults, metrics: `knowledge/hospitality-benchmarks.md` (HVS April 2024; CREFC Underwriting Principles; Hotels magazine 2024-11-04).
- Lender lanes and structure: `knowledge/hospitality-lender-criteria.md`.
- Franchise transfer: JMBM / Hospitality Net handbook (2012-08-07).
