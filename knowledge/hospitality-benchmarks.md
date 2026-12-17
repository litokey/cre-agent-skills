# Hospitality Benchmarks

Metrics, formulas, fee conventions and dated market context for U.S. hotels, short-term rentals (STR) and event venues. Used by every skill in the Hospitality v1 pack. Sources, dates and conflicts are in `research/hospitality/hospitality-benchmarks-research.md`.

Last updated: 2026-12-17. Scope: United States. Market figures are directional and dated; validate current local data before relying on them. Not financial, tax or legal advice.

---

## 1. Core Metrics (all property types that sell nights)

| Metric | Formula | Notes |
|---|---|---|
| Available room nights (ARN) | Rooms (or STR units) x days open in period | Use days actually open; seasonal closures reduce ARN, not occupancy |
| Occupancy | Room nights sold / ARN | Exclude owner-use and comp nights from sold nights; state the treatment |
| ADR (average daily rate) | Rooms revenue / room nights sold | Net of discounts; before taxes; STR ADR is usually quoted before cleaning fees |
| RevPAR | Rooms revenue / ARN = Occupancy x ADR | The one number that ties rate and volume |
| TRevPAR | Total revenue / ARN | Captures F&B, events, parking, fees |
| GOP and GOPPAR | Total revenue - departmental expenses - undistributed expenses; GOP / ARN | USALI structure; before management fees and fixed charges |
| Penetration indices | Subject metric / competitive-set metric x 100 | Occupancy index (MPI), ADR index (ARI), RevPAR index (RGI); 100 = fair share |
| Flow-through | Change in GOP / change in total revenue | Tests whether a revenue story reaches profit |

STR conventions: count each separately bookable unit as one "room". Cleaning fees charged to guests are revenue with an offsetting cleaning cost; show both rather than netting. Platform fees are a deduction from revenue or a distribution cost; state which.

## 2. Hotel P&L Structure (USALI)

The Uniform System of Accounts for the Lodging Industry (USALI), 12th Revised Edition (HFTP / AHLA, announced 2024), is the standard chart. Order:

1. Operated department revenue (rooms, F&B, other operated, miscellaneous)
2. Departmental expenses -> departmental profit
3. Undistributed operating expenses: administrative and general, information and telecommunications, sales and marketing, property operation and maintenance, utilities
4. Gross operating profit (GOP)
5. Management fees (base, incentive)
6. Non-operating income and expenses: rent, property and other taxes, insurance, other
7. EBITDA, then FF&E replacement reserve, then NOI used for valuation and loan sizing

Franchise fees (royalty, marketing / reservation, loyalty) sit inside the departmental and undistributed lines under USALI, not below GOP. A broker P&L that shows them as one line below GOP is reorganized, not wrong; rebuild it before comparing to benchmarks.

## 3. Fee and Reserve Conventions (repo defaults, each flagged as an assumption when used)

| Item | Repo default | Basis | Use as |
|---|---|---|---|
| Base management fee | 3.0% of total revenue (range 2%-4%) | HVS, April 2024 | Default for third-party managed hotels |
| Incentive management fee | 10%-20% of cash flow above an owner return hurdle of 8%-12% | HVS, April 2024 | Model only if the agreement is in hand |
| Lender minimum management fee | 3%-5% of effective gross income | CREFC Underwriting Principles | Use even when owner-operated |
| Total franchise cost | About 11.8% of rooms revenue (median; full-service higher, extended-stay lower) | HVS 2014 guide, via Lodging Magazine | Dated. Replace with the brand's FDD Item 5 and 6 fees |
| FF&E reserve | 4% of total revenue | Lender loan-document convention (Hotels magazine, 2024) | Default reserve below EBITDA; brands and lenders may require more |
| STR platform fee, host-only | 15.5% of booking subtotal (Airbnb, from 2026 for hosts on PMS software; 16% in Brazil and Mexico) | Airbnb, July and October 2026 | Use if the listing is on host-only pricing |
| STR platform fee, split | About 3% host side | Airbnb example, 2026 | Use only if the listing is still on split fees |
| STR operating cost | 30%-50% of gross revenue | Rabbu estimate cited by The Mortgage Reports, Nov 2026 | Sanity check, not a default |
| STR property manager | No sourced default | Get written quotes | Always label [A] |

## 4. Market Context (dated, directional)

| Item | Figure | Source and date |
|---|---|---|
| U.S. hotel RevPAR growth, 2026 | +4.4% (ADR +3.1%, demand +1.7%, supply +0.4%) | CoStar / Tourism Economics forecast, 2026-08-11 (raised from +0.6% in February 2026) |
| U.S. hotel RevPAR growth, 2026 and 2027 | +2.5% and +2.1%; occupancy 62.8% and 63.0% | CBRE Midyear Outlook 2026 (data May 2026) |
| U.S. hotel supply | 0.7% CAGR next three years; construction down 15 consecutive months | CBRE Midyear Outlook 2026 |
| U.S. STR outlook | Occupancy declining through 2026 toward 56.5% (May 2027); ADR growth +0.5% early 2026 | AirDNA 2026 Outlook, December 2025 |
| St. Louis STR market | ADR $152, occupancy 62%, revenue $31.5k per active listing, about 3,883 listings (trailing 12 months) | AirDNA market page, updated 2026-12-15 |
| Lodging CMBS delinquency | 5.94% (overall CMBS 7.73%) | Trepp via CRE Daily, November 2026 data, published 2026-12-02 |
| Lodging CMBS delinquency | 6.4% in March 2026 (6.5% March 2025; peak 23.2% June 2020) | KBRA, 2026-06-03 |

Forecasts disagree by source and vintage (CBRE +2.5% vs CoStar +4.4% for 2026). Cite the one used and its date; do not average them.

## 5. Event Venue Benchmarks

| Item | Figure | Source and date |
|---|---|---|
| Average U.S. wedding venue cost | $12,900 | The Knot Real Weddings Study (2025 weddings), 2026-05-06 |
| By guest count | 1-50: $6,500; 51-100: $10,400; 101+: $16,000 | Same |

National wedding averages include all-inclusive venues with catering. A rental-only hall prices below them. Use local comps; treat national figures as a ceiling check.

## 6. Taxes That Hit Nightly Revenue (City of St. Louis example, accessed 2026-12-17)

| Tax or fee | Rate | Authority | Who remits |
|---|---|---|---|
| Convention and Sports Tax | 3.5% | RSMo 67.657 | Operator; Airbnb collects local taxes on its bookings under a 2018 voluntary agreement |
| Convention and Tourism Tax | 3.75% | RSMo 67.619 | Same |
| State sales tax on rooms | 4.225% state rate (RSMo 144.020.1(6) taxes room charges at hotels, motels, inns) | Missouri DOR | Confirm platform vs operator with CPA |
| Local sales taxes | Varies | City and special districts | CPA |
| STR license fee | 3% of rent, quarterly | Ord. 72095 (2026-02-23) | STR operator, to the License Collector |

Guest-paid taxes are pass-through; the 3% STR license fee is an operator cost unless the agreement lets it be passed to guests. See `knowledge/local-str-regulation.md` for permit status.

## 7. Federal Items to Flag (for a CPA or attorney, never decided here)

- Passive activity: under Treas. Reg. 1.469-1T(e)(3)(ii)(A), property with an average period of customer use of seven days or less is not a "rental activity". Tax treatment of STR losses turns on this and on material participation. CPA.
- ADA Title III: an inn, hotel, motel or other place of lodging is a public accommodation, except a building with not more than five rooms for rent that the proprietor actually occupies as a residence (42 U.S.C. 12181(7)(A)). A non-owner-occupied STR building may fall inside. Attorney.
- Franchise disclosure: FTC Franchise Rule 16 CFR 436.5 requires the brand's FDD to list initial fees (Item 5), all other fees (Item 6) and any financial performance representations (Item 19). Use the FDD, not a sales deck.

---

## Related Research

- [Hospitality Benchmarks Research](research/hospitality/hospitality-benchmarks-research.md)
- [Local STR Regulation](knowledge/local-str-regulation.md)
