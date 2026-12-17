# Section 1031 Exchange Rules

Deadlines, identification rules, safe harbors, boot arithmetic, and mixed-use allocation rules for like-kind exchanges of U.S. real property. Sourced to the Internal Revenue Code, Treasury Regulations, revenue procedures, and IRS instructions; every source is listed with its date in `research/closing/section-1031-exchange-rules-research.md`. Rules as of 2026-12-17 access. This file is a reference for organizing work with a qualified intermediary (QI), CPA, and attorney. It is not tax advice, and every conclusion about whether an exchange qualifies belongs to the taxpayer's CPA or tax counsel.

---

## 1. What Qualifies

| Rule | Source | Practical effect |
|---|---|---|
| Real property only, for exchanges after 2017 | IRC 1031(a) as amended by TCJA; IRS "Like-kind exchanges - Real estate tax tips" (updated 2026-05-01) | Furniture, equipment, vehicles, kitchen equipment, goodwill, and other business assets are not like-kind. They are taxable boot if received, and their value on the sale side is not deferred |
| Held for productive use in a trade or business or for investment | IRC 1031(a); Treas. Reg. 1.1031(a)-1 | A personal residence, the owner's own unit, and property held primarily for sale (flips, dealer lots) do not qualify |
| Real property is like-kind to real property, improved or unimproved | IRS real estate tax tips page | Event hall for apartments, land for a building, all like-kind if both are held for investment or business |
| U.S. and foreign real property are not like-kind | IRC 1031(h) | Domestic only |
| Leasehold with 30 or more years to run is like-kind to a fee | Treas. Reg. 1.1031(a)-1(c)(2) | Count renewal options per counsel; a ground leasehold with under 30 years left is not like-kind to fee |
| Definition of real property: land, inherently permanent structures, structural components, and property state law classes as real | Treas. Reg. 1.1031(a)-3, T.D. 9935 (Fed. Reg. 2020-12-02) | Hood systems, walk-in coolers, and built-in equipment need a fixture analysis; movable equipment is personal property |
| Incidental personal property disregarded if 15% or less of the real property value and typically transferred with it | Treas. Reg. 1.1031(k)-1(c)(5); T.D. 9935 | Applies to the identification and receipt rules; personal property received is still boot for gain recognition |
| Partnership interests and other intangibles are not real property | Treas. Reg. 1.1031(a)-3; Form 8824 instructions | A partner cannot exchange an LP interest; "drop and swap" restructurings need tax counsel well before the PSA |

## 2. Deadlines (Deferred Exchange)

| Clock | Rule | Source |
|---|---|---|
| Identification period | Midnight of day 45 after the relinquished property transfers | Treas. Reg. 1.1031(k)-1(b)(2)(i) |
| Exchange period | Earlier of midnight day 180 or the due date (with extensions) of the return for the year of transfer | Treas. Reg. 1.1031(k)-1(b)(2)(ii) |
| Calendar days | The regulation gives no weekend or holiday extension | Treas. Reg. 1.1031(k)-1(b) |
| Return due date trap | A sale in Q4 can lose days if the return is filed unextended before day 180; file an extension | Form 8824 instructions |
| Presidentially declared disaster relief | IRS may postpone deadlines by notice | Check IRS disaster relief notices for the county |

Build every exchange calendar from the actual recorded transfer date, not the PSA closing date.

## 3. Identification Rules

| Rule | Limit | Source |
|---|---|---|
| Three-property rule | Up to 3 properties of any value | Treas. Reg. 1.1031(k)-1(c)(4)(i)(A) |
| 200% rule | Any number if aggregate FMV is 200% or less of relinquished property FMV | 1.1031(k)-1(c)(4)(i)(B) |
| 95% rule (rescue) | Over-identification survives only if 95% of the aggregate FMV of everything identified is acquired | 1.1031(k)-1(c)(4)(ii)(B) |
| Form | Written, signed by the taxpayer, unambiguous description (address or legal description), delivered to the QI or another non-disqualified party by day 45 | 1.1031(k)-1(c)(2)-(3) |
| Improvements to be built | Identify the property and describe improvements in as much detail as practical; only improvements in place at receipt count as like-kind | 1.1031(k)-1(e) |

## 4. Safe Harbors and Structures

| Structure | Key rules | Source |
|---|---|---|
| Qualified intermediary (QI) | Written exchange agreement; QI acquires and transfers the property (direct deeding is allowed); taxpayer has no right to receive, pledge, borrow, or otherwise obtain the funds before the exchange period ends, except the (g)(6) windows | Treas. Reg. 1.1031(k)-1(g)(4), (g)(6) |
| Disqualified person | The taxpayer's agent (including its attorney, accountant, broker, or employee who acted for it within 2 years before the transfer, other than for routine title, escrow, or financial services), and related parties, cannot serve as QI | Treas. Reg. 1.1031(k)-1(k) |
| Qualified escrow or trust | Cash security held with limits on taxpayer access | 1.1031(k)-1(g)(3) |
| (g)(6) access windows | Funds can be released after day 45 if nothing was identified, or after receipt of all identified property, or after a material contingency beyond the taxpayer's control fails after day 45 | 1.1031(k)-1(g)(6) |
| Reverse or improvement exchange (parking) | Exchange accommodation titleholder (EAT) holds title under a qualified exchange accommodation arrangement; identify relinquished property within 45 days; complete within 180 days; combined parking time 180 days or less | Rev. Proc. 2000-37 (modified by Rev. Proc. 2004-51) |
| Related-party exchange | If either related party disposes of the exchanged property within 2 years, the deferred gain is recognized, unless an exception applies (death, involuntary conversion, no tax-avoidance purpose) | IRC 1031(f); Form 8824 instructions, Part II |
| Dwelling unit with personal use (vacation or STR unit) | Safe harbor if, in each of the 2 years before (relinquished) or after (replacement): owned the full period, rented at fair rental 14+ days, personal use no more than the greater of 14 days or 10% of days rented | Rev. Proc. 2008-16 |
| Property used partly as a residence | Section 121 exclusion applies first to the residence portion, then 1031 defers gain on the business or investment portion; boot is first matched to the 121 portion | Rev. Proc. 2005-14 |

## 5. Boot Arithmetic

```
Realized gain     = Amount realized - Adjusted basis - Exchange expenses
Cash boot         = Cash or non-like-kind property received (including personal property at FMV)
Mortgage boot     = Liabilities relieved - (liabilities assumed or taken on + new cash added)
Recognized gain   = min(Realized gain, Net boot)   (never below zero)
Deferred gain     = Realized gain - Recognized gain
Replacement basis = Cost of replacement - Deferred gain (allocate across real and personal property)
```

Rules of thumb to keep full deferral (CPA to confirm on every deal):

- Buy replacement property of equal or greater price than the net sale price
- Reinvest all net equity held by the QI
- Replace relieved debt with new debt or added cash; cash added offsets mortgage boot, but debt does not offset cash boot received
- Exchange expenses (title, recording, broker, QI fee) generally reduce amount realized; loan costs and prorated operating items generally do not; prorations paid from exchange funds can create boot
- Report on Form 8824 for the year of transfer; a year-end straddle is reported in year 1

## 6. Mixed-Use and Operating-Business Properties

| Situation | Treatment | Who confirms |
|---|---|---|
| Owner lives in one unit | Split: residence portion under IRC 121 if ownership and use tests are met; investment portion under 1031 (Rev. Proc. 2005-14). Allocate price, basis, and debt by a consistent method | CPA |
| STR or vacation unit with owner stays | Rev. Proc. 2008-16 safe harbor test by year; outside it, facts and circumstances | CPA |
| Event venue, ghost kitchen, or hotel operated by the owner | Real property (land, building, structural components) is like-kind. FF&E, kitchen equipment, booking systems, trade name, and goodwill are not | CPA; cost segregation or appraiser for allocation |
| Purchase price allocation | Allocate between real property and personal property in the PSA or a schedule; for an asset sale of a trade or business, Form 8594 rules (IRC 1060) may apply | CPA and attorney |
| Incidental personal property | 15% test for identification only; still boot if received | CPA |
| Fixtures | State law and Treas. Reg. 1.1031(a)-3 decide; a hood or walk-in can be real property or equipment depending on attachment and permanence | Attorney and CPA |
| Ground leasehold as replacement | Like-kind to fee if 30+ years remain | Tax counsel on how options count |
| Sale-leaseback or seller-financing | A note received is boot unless structured through the QI; a long leaseback (30+ years) can be recast as an exchange of fee for leasehold | Tax counsel |

## 7. State Conformity

States follow IRC 1031 in different ways: some require nonresident withholding on sales, some track deferred gain after the taxpayer moves replacement property out of state. Check the relinquished-property state and the replacement-property state with the CPA. Do not assume conformity.

## 8. Red Flags

- Proceeds wired to the seller or its attorney instead of the QI
- QI is the taxpayer's attorney, CPA, or broker who has worked for the taxpayer in the past 2 years
- Identification letter not delivered, unsigned, or vague (no address or legal description)
- Replacement contract closing date after day 180 or after the unextended return due date
- Replacement property bought by a different taxpayer entity than the seller of the relinquished property (title-holding entity mismatch)
- Personal property (FF&E, kitchen equipment, goodwill) not separately priced on a mixed-use deal
- Related-party seller or buyer on either leg
- Owner-occupied unit included in the exchange value without a 121 / 1031 split
- Refinancing proceeds pulled just before the sale (step-transaction risk; tax counsel)
