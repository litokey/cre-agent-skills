# Ground Lease Structures

Terms, rent mechanics, financeability tests, and valuation rules for ground leases on U.S. commercial and mixed-use property. Sources and dates are in `research/legal/ground-lease-structures-research.md`. Lender rules cited here are as of 2026-12-17 access; agency guides change by bulletin, so re-check the current section before relying on a number. Not legal advice: ground lease drafting and review belong to real estate counsel, and financeability conclusions belong to the lender.

---

## 1. Parties and Forms

| Form | Who builds | Typical use |
|---|---|---|
| Unsubordinated ground lease | Tenant finances the leasehold only; fee stays unencumbered | Most institutional ground leases; landlord takes no construction risk |
| Subordinated ground lease | Fee owner joins the leasehold mortgage and puts the land at risk | Landlord trades risk for higher rent; lender sizing improves |
| Ground lease of existing improvements | Tenant takes building and land | Sale-leaseback of land under an operating asset; churches and institutions monetizing land |
| Sandwich lease / master lease | Middle party subleases to operators | Adaptive reuse with an operator; check sublease rights and non-disturbance |

Typical term: 50 to 99 years (Holland & Knight, 2025-12-02). Term length drives financing, 1031 treatment, and value.

## 2. Term Tests

| Test | Rule | Source |
|---|---|---|
| Freddie Mac Multifamily, fully amortizing loan | Remaining term (excluding renewals at lessor discretion) at least 10 years past maturity | Freddie Mac MF Guide ch. 30 (bulletin 2026-08-25) |
| Freddie Mac, partial amortization or IO, subordinated lease | Longer of amortization plus IO period, or 20 years past maturity | Same |
| Freddie Mac, partial amortization or IO, unsubordinated lease | At least 30 years past maturity | Same |
| Fannie Mae Multifamily | Guide Part II, ch. 1, sec. 106 (Ground Leased Properties) and Form 6479 ground lease review; confirm current term test with the DUS lender | Fannie Mae MF Guide |
| SBA 7(a) / 504 | Lessor consent to leasehold mortgage and collateral assignment of the ground lease; lender rights to notice, cure (60 days cited), and foreclosure; confirm term vs maturity under current SOP 50 10 8 with the lender | Starfield & Smith (2021-11-03); SBA SOP 50 10 8 |
| Section 1031 | Leasehold with 30+ years to run is like-kind to fee | Treas. Reg. 1.1031(a)-1(c)(2) |

Rule of thumb for a non-agency lender: 10 to 20 years beyond loan maturity for amortizing debt, longer for interest-only. This is an assumption; confirm with the lender.

## 3. Rent Mechanics

| Structure | How it works | Risk |
|---|---|---|
| Fixed with bumps | Stated increases, often 10% every 5 years or 1.5-2.5% a year (assumption; confirm with comps) | Predictable; lender-friendly |
| CPI-indexed | Adjusts to an index, often with a floor and cap | Unbounded without a cap |
| Fair market value reset | Rent resets every 20-25 years to a percentage of land value, typically 5-6% (Law.com / NYLJ, 2019-12-17) | Largest financing risk; can make the leasehold unfinanceable if uncapped |
| Percentage rent | Base plus a share of tenant revenue | Ties landlord to operating business |
| Prepaid rent | Lump sum for the term | Removes reset risk; tax treatment to CPA |

FMV reset drafting must state:

- Valuation basis: land "vacant and unencumbered" or "as encumbered by this lease". Courts tend to read silence as encumbered (NYLJ). Vacant and unencumbered at highest and best use is the tenant's worst case
- Use assumed for valuation (current permitted use vs highest and best use)
- Floor (no decrease below prior rent) and cap (maximum increase)
- Appraiser qualifications, baseball or three-appraiser arbitration, and timeline
- Lender visibility into reset before loan maturity

## 4. Leasehold Mortgagee Protections (Financeability Checklist)

Drawn from Freddie Mac MF Guide 30.3-30.4 (unsubordinated provisions dated 2025-02-27) and Holland & Knight (2025-12-02). A lease missing any item usually needs an amendment or a landlord estoppel and recognition agreement before a lender will close.

- Express right to mortgage the leasehold without landlord consent
- Notice to the leasehold mortgagee of every tenant default, with copies of non-billing notices
- Mortgagee cure period beyond the tenant's: Freddie Mac requires at least 10 days past any monetary grace period and 60 days past any non-monetary grace period, extended for defaults that need possession to cure
- No termination, surrender, cancellation, or material amendment without mortgagee consent
- Foreclosure and deed-in-lieu permitted without landlord consent; one free assignment after foreclosure
- New lease to the mortgagee on the same terms if the lease terminates, including by rejection in tenant bankruptcy
- Casualty: no termination while the loan is outstanding; mortgagee participates in adjustment and holds proceeds
- Condemnation: award split protects the leasehold value and the debt
- Estoppel certificates from the landlord on request, within a set number of days
- No merger of fee and leasehold
- Mortgagee liability limited to its interest; release on assignment
- Fee mortgage (if any) subordinate to the ground lease, or with a non-disturbance agreement
- Leasehold title insurance (ALTA 13 leasehold endorsements)

## 5. Use, Transfer, and End of Term

- Use clause broad enough for the business plan and lender's foreclosure buyer; event, food service, STR, or residential uses named if planned
- Assignment and subletting: free transfer or a defined consent standard; change-of-control definitions
- Landlord's purchase option, ROFR, or ROFO on the leasehold, and tenant's option or ROFR on the fee
- Reversion: who owns improvements at expiry; demolition obligation; surrender condition
- Historic designation, deed restrictions, or institutional landlord rules (religious, university, municipal) that limit use or alterations
- Real estate taxes: tenant pays taxes on land and improvements; check whether the land is tax-exempt in the landlord's hands and becomes taxable when leased

## 6. Valuation and Underwriting

| Item | Method |
|---|---|
| Leasehold value | PV of leasehold NOI (NOI after ground rent) over the remaining term plus any reversion to the tenant; no terminal value at expiry unless the tenant owns improvements |
| Fee (leased fee) value | PV of ground rent plus PV of reversion at expiry |
| Term decay | Leasehold value falls faster as the term falls below roughly 40-50 years because lenders and buyers shorten hold periods (assumption; confirm with appraiser) |
| Ground rent coverage | NOI before ground rent / ground rent; leasehold DSCR uses NOI after ground rent |
| Cap rate | Leasehold cap rates run above fee cap rates for the same asset; the spread widens with shorter terms and FMV resets (assumption; use appraiser comps) |

## 7. Red Flags

- Remaining term below the lender test or below 30 years when a 1031 exchange depends on it
- Uncapped FMV reset on a vacant-and-unencumbered basis before loan maturity
- No new-lease right for the mortgagee or termination right for any default
- Landlord consent needed to mortgage, sublease, or assign at foreclosure
- Use clause narrower than the business plan
- Unrecorded lease with no memorandum of lease
- Fee mortgage senior to the ground lease with no non-disturbance agreement
- Landlord is a religious, municipal, or nonprofit entity whose own approvals (diocese, board, council) are needed for amendments, estoppels, or consents
