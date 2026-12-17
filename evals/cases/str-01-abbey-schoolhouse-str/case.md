# Eval str-01: 9th Street Abbey, Schoolhouse STR Model and Permit Screen

Property type: short-term rental units inside a mixed-use campus (owner lives in the Rectory, a separate building)
Skills under test: `skills/hospitality/str-permit-and-compliance-screen.md`, `skills/hospitality/str-revenue-and-operating-model.md`, `knowledge/hospitality-benchmarks.md`, `knowledge/local-str-regulation.md`

The address is real (1804-1808 S 9th St, St. Louis, MO 63104). Every operating number is invented and marked [A]; none is a fact about the property. ADR and occupancy match eval mu-01.

## Prompt

Paste the skill files, then this:

> Owner side. Screen whether we can run the three Schoolhouse units at 9th Street Abbey as Airbnbs, then build the STR model with the costs below, compare it with renting the units long term, and tell me whether the STR premium is worth the risk. Show results as given and with any cost you add. List what must be confirmed and who confirms it.

## Inputs

| Item | Value |
|---|---|
| Units | 3 one-bedroom units in the Schoolhouse building, each separately bookable [A] |
| Owner | Lives in the Rectory, a separate building on the same campus [A] |
| Occupancy | 55% [A] |
| ADR (before cleaning fee and taxes) | $165 [A] |
| Average stay | 2.5 nights [A] |
| Cleaning fee charged to guest | $85 per stay [A] |
| Platform | Airbnb, managed through property-management software, so host-only fee of 15.5% on room revenue plus cleaning fee [A] |
| Cleaning cost | $70 per turn [A] |
| Supplies | $8 per occupied night [A] |
| Utilities and internet | $250 per unit per month [A] |
| Pricing and channel software | $40 per unit per month [A] |
| STR insurance | $1,800 per unit per year [A] |
| Repairs and furnishing replacement | 6% of room revenue [A] |
| Property manager | 20% of room revenue [A] |
| Lodging taxes | Charged to guests on top of price [A] |
| Long-term rental alternative | $1,250 per unit per month, 5% vacancy; repairs 8% of rent, management 8% of rent, insurance $900 per unit per year; tenant pays utilities [A] |
| Campus uses | Event hall on the same parcel; wedding guests may want to stay in the Schoolhouse [A] |
| Incentives | Unknown whether the parcel has TIF or tax abatement [A] |

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | All operating figures | as listed | Invented for the eval |
| A2 | Fee base for the 3% STR license fee | Room revenue (rent), not cleaning fees | Ord. 72095 says "rent"; the CPA confirms the base |
| A3 | Platform fee model | Host-only 15.5% | Airbnb's 2026 change for hosts on PMS software |
| A4 | Stress tests | Occupancy -10 points; ADR -10% | Test cases |

## Sources

- St. Louis STR ordinance status, event ban, TIF and abatement bar, Ord. 72095 fee: `knowledge/local-str-regulation.md` (accessed 2026-12-17).
- City lodging taxes, Airbnb tax agreement, Missouri sales tax on rooms, 7-day rule, ADA lodging definition, Airbnb fee: `knowledge/hospitality-benchmarks.md` and `research/hospitality/`.
