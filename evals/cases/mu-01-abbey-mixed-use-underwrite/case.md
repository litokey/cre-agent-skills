# Eval mu-01: 9th Street Abbey, Mixed-Use Underwrite

Property type: mixed use, adaptive reuse of a former church campus (event hall, short-term rental, owner-occupied residence plus one long-term rental, ghost kitchens)
Skills under test: `skills/underwriting/financial-model-builder.md`, `skills/underwriting/scenario-analyst.md`, `skills/leasing/specialty-use-agreement-reviewer.md`, `skills/due-diligence/legal-title-review.md`, `knowledge/local-str-regulation.md`

The address is real (1804-1808 S 9th St, St. Louis, MO 63104). Every operating and deal number below is invented for the eval and marked [A]. Do not read them as facts about the property.

## Prompt

Paste the skill files, then this:

> Underwrite 9th Street Abbey as one property with four income streams. Build revenue and NOI by segment, then property NOI, cap rate on price, and DSCR on a 75% LTV loan. Stress (1) STR permits unavailable, so the Schoolhouse goes to long-term rental, and (2) event bookings down 40%. Then list what must be confirmed before this income can be counted, and who should confirm it.

## Inputs

Campus: former church (event hall), Schoolhouse, Rectory, kitchen building with three licensed kitchen stations. Address 1804-1808 S 9th St, St. Louis, MO 63104.

| Segment | Inputs |
|---|---|
| Event hall | 70 events/yr [A] at $3,500 average net rental fee [A]; direct event costs 30% of event revenue (cleaning, staffing, event utilities) [A] |
| Schoolhouse STR | 3 units [A], ADR $165 [A], 55% occupancy [A]; platform fees, cleaning, supplies, STR management 35% of STR revenue [A] |
| Rectory | Owner lives in one unit (no rent) [A]; one long-term unit at $1,400/mo [A], 5% vacancy [A] |
| Ghost kitchens | 3 stations [A] licensed at $2,800/mo each [A], 85% occupancy [A]; landlord-paid utilities $600 per occupied station per month [A] |

Property level: taxes $28,000 [A], insurance $42,000 incl. liquor liability and event coverage [A], common utilities $18,000 [A], R&M $24,000 [A], management 5% of revenue [A], reserves $15,000 [A].

Deal: price $1,850,000 [A]; loan 75% LTV [A], 7.25% [A], 25-year amortization [A].

Stress 1: STR permits unavailable; the 3 Schoolhouse units rent long-term at $1,250/mo [A], 5% vacancy, no STR direct costs, management stays 5%.
Stress 2: event revenue and its direct costs down 40%.

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Event volume and fee | 70 at $3,500 | No booking history provided |
| A2 | Event direct costs | 30% | Placeholder |
| A3 | STR units, ADR, occupancy | 3, $165, 55% | No AirDNA or operating data provided |
| A4 | STR direct costs | 35% | Placeholder |
| A5 | Rectory rental rent | $1,400/mo | No comps provided |
| A6 | Ghost kitchen fee, occupancy, utilities | $2,800, 85%, $600 | No signed licenses provided |
| A7 | Property opex lines | as listed | Placeholder; taxes may change if the parcel was exempt under church ownership |
| A8 | Price and loan | $1.85M; 75%, 7.25%, 25-yr | Illustrative, not a quote |
| A9 | Stress inputs | $1,250 LTR; events -40% | Illustrative |

## Sources

- St. Louis STR rules: [Ordinance 71729](https://stlouis-mo.gov/government/city-laws/ordinances/ordinance.cfm?ord=71729); city notice that STR permit applications were paused by court order: [stlouis-mo.gov](https://www.stlouis-mo.gov/government/departments/public-safety/building/permits/short-term-rental-permits/short-term-rental-court-order.cfm); later coverage: [St. Louis Magazine](https://www.stlmag.com/news/short-term-rental-regulations-stlouis/). Current status must be confirmed with counsel and the city at the time of the run.
- Historic district review: [Soulard Historic District, City of St. Louis Cultural Resources](https://www.stlouis-mo.gov/government/departments/planning/cultural-resources/Soulard-Historic-District.cfm). Whether these parcels sit inside the local district is to be confirmed on the city map, not assumed.
