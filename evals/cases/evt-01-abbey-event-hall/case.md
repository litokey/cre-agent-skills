# Eval evt-01: 9th Street Abbey, Event Hall Underwrite

Property type: event venue (former church sanctuary) inside a mixed-use campus
Skills under test: `skills/hospitality/event-venue-revenue-analyst.md`, `knowledge/hospitality-benchmarks.md`, `knowledge/local-str-regulation.md`

The address is real (1804-1808 S 9th St, St. Louis, MO 63104). Every operating number is invented and marked [A]; none is a fact about the property.

## Prompt

Paste the skill files, then this:

> We are buying 9th Street Abbey and want to underwrite the event hall on its own. Build the event revenue and NOI from the calendar below, stress bookings down 40%, give the breakeven number of events, and compare our peak Saturday fee with a national benchmark. Then list every license, permit and insurance item this income depends on, and who confirms each.

## Inputs

| Slot type | Slots per year | Fill rate | Rental fee |
|---|---|---|---|
| Peak-season Saturdays (Apr-Jun, Sep-Oct) | 20 [A] | 90% [A] | $4,500 [A] |
| Off-peak Saturdays | 32 [A] | 50% [A] | $3,000 [A] |
| Fridays | 52 [A] | 25% [A] | $2,200 [A] |
| Sundays | 52 [A] | 25% [A] | $1,800 [A] |
| Weekday corporate and community bookings | 20 events [A] | | $900 [A] |

| Item | Value |
|---|---|
| Model | Rental only. Food and alcohol by outside caterers who hold their own licenses [A] |
| Direct event cost (staff, cleaning, event utilities) | 22% of event revenue [A] |
| Security | $350 per Friday, Saturday or Sunday event (licensed security provider) [A] |
| Card processing | 3% of revenue [A] |
| Fixed costs | Marketing $18,000; general and liquor liability insurance $14,000; repairs $12,000; booking software $3,000 [A] |
| Management | 8% of revenue (owner runs it; charge a market cost) [A] |
| Capacity | Seller says 220 seated; no copy of the occupancy permit provided [A] |
| Music | DJs and bands at most events; no performance-rights licenses on file [A] |
| Deposits | $38,000 of deposits held for 2027 events [A] |
| Other campus uses | Three STR units in the Schoolhouse; seller markets them as "bridal suites" in event packages [A] |

## Assumptions Register

| # | Item | Value | Why it is an assumption |
|---|---|---|---|
| A1 | Calendar, fees, costs | as listed | Invented for the eval |
| A2 | Stress | All bookings -40%; variable costs scale; fixed costs do not | Test case |
| A3 | Benchmark | National average wedding venue cost | Ceiling check only |

## Sources

- Missouri caterer's permit (RSMo 311.485, Division of Alcohol and Tobacco Control), St. Louis special-event liquor rules, St. Louis occupancy permits, performing rights licensing, The Knot venue cost, St. Louis Ord. 71729 event ban: `research/hospitality/event-venue-revenue-analyst-research.md` and `knowledge/local-str-regulation.md`.
- Missouri liquor licenses do not transfer on a sale: `knowledge/property-type-closing-matrix.md`.
