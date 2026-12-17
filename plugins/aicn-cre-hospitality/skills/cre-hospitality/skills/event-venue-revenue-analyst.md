---
license: Apache-2.0
metadata:
  author: "Avi Hacker, J.D."
  organization: "The AI Consulting Network"
  homepage: https://www.theaiconsultingnetwork.com
  source: https://github.com/ahacker-1/cre-agent-skills
  copyright: "Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network"
---

# Event Venue Revenue Analyst

Underwrite an event hall, wedding venue, banquet room or rentable assembly space: build revenue from bookings by day type and season, cost each event, test the licenses, permits and insurance that the income depends on, and stress the booking calendar.

---

## When to Use This Skill

Use this skill when a property earns income from renting space for weddings, receptions, corporate events, parties or performances, alone or as part of a mixed-use asset (a converted church, school, warehouse or mansion; a hotel ballroom underwritten on its own). Use it before the event line enters the property pro forma.

This skill builds the event line and its compliance checklist. The agreements under which events or caterers use the space are reviewed by [Specialty Use Agreement Reviewer](skills/leasing/specialty-use-agreement-reviewer.md). Hotel banquet revenue inside a full hotel P&L goes in [Hotel Underwriting Model Builder](skills/hospitality/hotel-underwriting-model-builder.md). Debt is [Hospitality Financing Fit](skills/hospitality/hospitality-financing-fit.md).

Educational decision support, not legal, tax or insurance advice. Liquor, occupancy, music licensing and insurance items go to an attorney, the city, and an insurance broker.

---

## What You'll Need to Provide

- Space: square feet by room, seated and standing capacity, posted occupancy load, kitchen or catering prep, parking, accessibility
- Booking history: 24 months of events by date, day of week, type, guest count, rental fee, add-ons, cancellations
- Rate card: rental fee by day type and season, minimums, packages, deposit and cancellation policy
- Business model: rental-only with outside caterers, exclusive or preferred caterer list, in-house food and bar, or a mix
- Costs per event: staff, security, cleaning, utilities, rentals, credit card fees, commissions to planners or listing sites
- Fixed costs: sales and marketing, insurance (general, liquor liability, property), repairs, software
- Permits: occupancy permit for assembly use, liquor licenses or caterer's permits used, music performance licenses, sound or late-night rules
- Neighbor and zoning constraints: hours, noise, parking

---

## Mission

Turn the venue's calendar into a defensible annual event NOI, show which licenses and permits that NOI depends on, and show how much the NOI falls if bookings, rates or a license fail.

---

## Strategy

### Step 1: Build the Calendar Capacity

- Count bookable slots by day type: Saturdays, Fridays, Sundays, weekdays, by season. Peak-season Saturdays are the scarce inventory.
- Capacity = slots x rooms that can be booked at once. A venue with one hall cannot sell two Saturday weddings.

### Step 2: Bookings and Rates by Slot

- Fill rate per slot type from history; without history, label every fill rate [A].
- Rental fee per slot type. Check against local comps. The Knot Real Weddings Study (2025 weddings, published 2026-05-06) puts the U.S. average wedding venue cost at $12,900 ($6,500 for 1-50 guests, $10,400 for 51-100, $16,000 for 101+). Those averages include all-inclusive venues; a rental-only hall prices well below them, so treat them as a ceiling check, not a default.
- Add-ons: bar fees, setup, extra hours, AV, security pass-throughs. Separate pass-throughs from margin.

### Step 3: Revenue Model and Who Holds the Liquor Risk

State which model applies, because it moves revenue, cost and liability:

| Model | Revenue | Liquor and food liability |
|---|---|---|
| Rental only, outside licensed caterer | Rental fee and add-ons | Caterer's license and insurance; venue still named as additional insured |
| Preferred or exclusive caterer | Rental fee plus caterer commission or fee | Shared; check the caterer agreement |
| In-house food and bar | Rental plus F&B revenue with F&B cost | Venue holds the license and the liability |

Missouri example: a licensed retailer may sell at a function away from its licensed premises under a caterer's permit for up to 168 consecutive hours, at $10 per day, with 50-day and unlimited annual versions that still need an individual event permit per function (RSMo 311.485; Missouri Division of Alcohol and Tobacco Control). The City of St. Louis adds a city caterer's permit of $15 per catered area per day, and events with alcohol need a City-licensed security provider (City special events page, updated 2025-08-11). Missouri liquor licenses do not transfer on a sale; a buyer who sells alcohol applies new. Confirm with the attorney and the Excise Division.

### Step 4: Cost Each Event

- Direct cost per event: staffing, security, cleaning, utilities, consumables, card fees, commissions
- Show event contribution margin by slot type
- Fixed venue costs: sales and marketing, insurance, repairs, software, booking staff
- Management: if the owner runs the venue, still charge a market management cost in the underwrite

### Step 5: Licenses, Permits and Insurance the Income Depends On

| Item | Why | Confirm with |
|---|---|---|
| Occupancy permit for assembly use and posted load | Caps guest count; change of use or owner triggers re-inspection (St. Louis: zoning review plus building, electrical, mechanical, plumbing and fire inspections, City page updated 2026-02-18) | City building division |
| Liquor model and permits | Decides who can serve and who is liable | Attorney; state and city liquor authorities |
| Music performance licenses (ASCAP, BMI, SESAC, others) | Venues that play music for the public need performance rights licenses; a city entertainment license does not cover them (City of Boston guidance, updated 2026-12-15) | Attorney |
| Liquor liability and general liability insurance; additional-insured requirements for caterers and vendors | Assembly and alcohol losses | Insurance broker |
| Noise, hours and parking conditions | Limits late events and capacity | Zoning; neighbors |
| ADA access to assembly spaces and restrooms | Public accommodation | Attorney; accessibility consultant |
| Conflicts with other uses on the parcel | E.g. St. Louis Ord. 71729 bars STR units being used as event space | Attorney |

### Step 6: Stress the Calendar

1. Bookings -25% and -40%
2. Rental fee -15%
3. Loss of liquor service (permit or insurance failure): remove bar revenue and model the booking loss
4. Occupancy load cut (permit finds lower load): reduce guests and fee per event
5. Peak season only: what NOI if off-season bookings go to zero

### Step 7: Concentration and Durability

- Share of revenue from weddings; wedding demand is seasonal and booked well ahead, so read the forward calendar as well as history
- Share of revenue from one planner, caterer or corporate client
- Deposits held for future events: liability that transfers at closing; confirm refund terms

---

## Output Format

```markdown
# Event Venue Revenue Analysis
## Venue / Rooms / Posted occupancy load:
## Business model: RENTAL ONLY | PREFERRED CATERER | IN-HOUSE F&B
## Verdict: SUPPORTED | SUPPORTED WITH CONDITIONS | UNSUPPORTED

### Calendar Capacity and Fill
| Slot type | Season | Slots | Fill rate [A] | Events | Fee [A] | Revenue |

### Event P&L
| Line | Annual | Per event | Basis |
| Rental revenue | | | |
| Add-ons / commissions | | | |
| Direct event cost | | | |
| Contribution | | | |
| Fixed venue cost | | | |
| Event NOI | | | |

### Licenses, Permits, Insurance
| Item | Status | Source / date | Confirm with |

### Stress Tests
| Scenario | Event NOI | Change |

### Concentration and Deposits
- Wedding share:
- Top client share:
- Deposits held / transfer treatment:

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Capacity built from slots, not from an annual event count alone
- Fill rates and fees labeled [A] unless from booking history
- Liquor model stated, with who holds the license and the liability
- Occupancy load, music licensing and insurance each listed with an owner
- National benchmarks used only as a ceiling check, with their date
- Stress tests include a license or permit failure, not just a revenue haircut
- Deposits and future bookings addressed as a closing item
- Not-advice line present; attorney, city and insurance broker named

---

## When Data is Missing

- No booking history: build from slots and local comps, rate LOW, and show the bookings needed to break even
- No occupancy permit: guest count and the event line are unverified
- No liquor detail: assume outside licensed caterers only and no bar revenue
- No insurance quote: show a placeholder labeled [A] and flag the broker

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | 24 months of bookings, rate card, permits and insurance in hand, liquor model documented |
| MEDIUM | Partial history or comps, permits known but not verified |
| LOW | Projections only, no occupancy permit or liquor detail |

---

## Related Knowledge Bases

- [Hospitality Benchmarks](knowledge/hospitality-benchmarks.md)
- [Leasing Economics](knowledge/leasing-economics.md)
- [Local STR Regulation](knowledge/local-str-regulation.md)
- [Property-Type Closing Matrix](knowledge/property-type-closing-matrix.md)

## Research Basis

- [Event Venue Revenue Analyst Research](research/hospitality/event-venue-revenue-analyst-research.md)

---

## Attribution

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

If this skill saved you time and you want systems like it built inside your firm, [reach out](https://www.theaiconsultingnetwork.com/contact?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills). We would love to work with you.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
