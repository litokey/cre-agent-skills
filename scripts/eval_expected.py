#!/usr/bin/env python3
"""Compute the numeric answers for every eval case in evals/cases/.

Each case's inputs are restated here as plain Python, so the expected numbers in
evals/cases/<case>/expected.json can be re-derived and checked instead of trusted.

Usage:
  python3 scripts/eval_expected.py            # print every case's numbers
  python3 scripts/eval_expected.py --write    # rewrite the "numbers" block of each expected.json
  python3 scripts/eval_expected.py --check    # exit 1 if any expected.json disagrees

Standard library only. Conventions follow knowledge/underwriting-calc.md and
knowledge/leasing-economics.md: monthly discounting at r/12, payments in arrears,
TI and LC at lease start.
"""
import argparse
import json
import os
import sys

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CASES_DIR = os.path.join(REPO_ROOT, "evals", "cases")


# ---------- shared math ----------

def annual_debt_service(loan, rate, amort_years):
    i = rate / 12
    n = amort_years * 12
    return loan * i / (1 - (1 + i) ** -n) * 12


def pv(cashflows, rate):
    """cashflows: list of (month, amount); month 0 = today, discounted at rate/12."""
    i = rate / 12
    return sum(a / (1 + i) ** m for m, a in cashflows)


def level_annuity_factor(rate, n_months):
    i = rate / 12
    return i / (1 - (1 + i) ** -n_months)


def rent_schedule(start_psf, bump, months, area, free_months=0, step=None, start_month=1):
    """Monthly rent cash flows. Annual bump on each lease anniversary, or explicit
    per-year psf list via step. Free months at the start abate base rent."""
    flows = []
    gross = 0.0
    free = 0.0
    for k in range(months):
        yr = k // 12
        psf = step[yr] if step else start_psf * (1 + bump) ** yr
        amt = psf * area / 12
        gross += amt
        if k < free_months:
            free += amt
            amt = 0.0
        flows.append((start_month + k, amt))
    return flows, gross, free


def lease_metrics(flows, gross, free, upfront, upfront_month, area, months, rate):
    """Undiscounted NER, NPV, discounted NER per the leasing-economics KB."""
    pv_rent = pv(flows, rate)
    pv_costs = pv([(upfront_month, upfront)], rate)
    npv = pv_rent - pv_costs
    years = months / 12
    ner_undisc = (gross - free - upfront) / (years * area)
    ner_disc = npv * level_annuity_factor(rate, months) * 12 / area
    if upfront_month:
        # Level the NPV over the months the lease actually runs, discounted back.
        i = rate / 12
        ann = sum(1 / (1 + i) ** (upfront_month + k + 1) for k in range(months))
        ner_disc = npv / ann * 12 / area
    return npv, ner_undisc, ner_disc


def r(x, nd=0):
    return round(x, nd)


# ---------- cases ----------

def mf01():
    units = 210
    price = 28_500_000
    t12_gpr = 3_024_000
    t12_vac, t12_conc, t12_bad = 131_040, 22_680, 17_640
    t12_egi = 2_986_740
    t12_opex = 1_096_833
    t12_noi = t12_egi - t12_opex
    t12_taxes = 300_000
    reserves = 300 * units
    uw_taxes = 0.0125 * price
    uw_noi = t12_noi - reserves - (uw_taxes - t12_taxes)
    loan = 0.65 * price
    ds = annual_debt_service(loan, 0.0625, 30)
    return {
        "t12_noi": r(t12_noi),
        "t12_cap_rate_pct": r(t12_noi / price * 100, 2),
        "economic_loss_pct_of_gpr": r((t12_vac + t12_conc + t12_bad) / t12_gpr * 100, 2),
        "t12_expense_ratio_pct": r(t12_opex / t12_egi * 100, 1),
        "t12_opex_per_unit": r(t12_opex / units),
        "added_reserves": r(reserves),
        "tax_increase_on_reassessment": r(uw_taxes - t12_taxes),
        "uw_noi": r(uw_noi),
        "uw_cap_rate_pct": r(uw_noi / price * 100, 2),
        "loan_amount": r(loan),
        "annual_debt_service": r(ds),
        "dscr_uw": r(uw_noi / ds, 2),
        "debt_yield_uw_pct": r(uw_noi / loan * 100, 2),
    }


def off01():
    area, rate = 10_000, 0.08
    # Renewal: 60 mo from month 1, $29.00 FSG, 3% bumps, 3 mo free, TI $15, LC $4, paid at month 0.
    rf, rg, rfree = rent_schedule(29.00, 0.03, 60, area, free_months=3)
    r_up = (15 + 4) * area
    r_npv, r_ner_u, r_ner_d = lease_metrics(rf, rg, rfree, r_up, 0, area, 60, rate)
    # Trade-out: 6 mo downtime (carry $12/RSF/yr unrecovered opex + $1.50 make-ready at month 0),
    # then 60 mo lease from month 7, $33.00 FSG, 3% bumps, 4 mo free, TI $35, LC $8 at month 6.
    down = 6
    carry = [(m, 12.0 * area / 12) for m in range(1, down + 1)]
    tf, tg, tfree = rent_schedule(33.00, 0.03, 60, area, free_months=4, start_month=down + 1)
    t_up = (35 + 8) * area
    t_npv_lease = pv(tf, rate) - pv([(down, t_up)], rate)
    make_ready = 1.50 * area
    t_npv = t_npv_lease - pv(carry, rate) - make_ready

    def tradeout_npv(dt):
        c = [(m, 12.0 * area / 12) for m in range(1, dt + 1)]
        f, _, _ = rent_schedule(33.00, 0.03, 60, area, free_months=4, start_month=dt + 1)
        return pv(f, rate) - pv([(dt, t_up)], rate) - pv(c, rate) - make_ready

    # Renewal starting rent at which renewal NPV equals trade-out NPV (6 mo downtime).
    lo, hi = 10.0, 40.0
    for _ in range(80):
        mid = (lo + hi) / 2
        f, g, fr = rent_schedule(mid, 0.03, 60, area, free_months=3)
        if pv(f, rate) - r_up < t_npv:
            lo = mid
        else:
            hi = mid
    return {
        "renewal_npv": r(r_npv),
        "renewal_ner_undiscounted_psf": r(r_ner_u, 2),
        "renewal_ner_discounted_psf": r(r_ner_d, 2),
        "tradeout_npv": r(t_npv),
        "npv_advantage_renewal": r(r_npv - t_npv),
        "tradeout_downtime_carry_undiscounted": r(12.0 * area / 12 * down),
        "tradeout_npv_at_zero_downtime": r(tradeout_npv(0)),
        "renewal_start_rent_breakeven_psf": r(hi, 2),
    }


def ret01():
    area, rate = 4_000, 0.08
    # A: 120 mo, $28 yrs 1-5, $31 yrs 6-10, 4 mo free (net), TI $40, LC $9
    step = [28.0] * 5 + [31.0] * 5
    af, ag, afree = rent_schedule(None, 0, 120, area, free_months=4, step=step)
    a_npv, a_u, a_d = lease_metrics(af, ag, afree, (40 + 9) * area, 0, area, 120, rate)
    # B: 84 mo, $30 start, 2.5% bumps, 2 mo free, TI $20, LC $6
    bf, bg, bfree = rent_schedule(30.0, 0.025, 84, area, free_months=2)
    b_npv, b_u, b_d = lease_metrics(bf, bg, bfree, (20 + 6) * area, 0, area, 84, rate)
    # Co-tenancy stress on B: anchor goes dark at month 25, rent falls to 50% for 12 months.
    bf_stress = [(m, a * 0.5 if 25 <= m <= 36 else a) for m, a in bf]
    b_stress_npv = pv(bf_stress, rate) - (20 + 6) * area
    b_stress_d = b_stress_npv * level_annuity_factor(rate, 84) * 12 / area
    return {
        "a_ner_undiscounted_psf": r(a_u, 2),
        "a_ner_discounted_psf": r(a_d, 2),
        "a_npv": r(a_npv),
        "b_ner_undiscounted_psf": r(b_u, 2),
        "b_ner_discounted_psf": r(b_d, 2),
        "b_npv": r(b_npv),
        "b_ner_discounted_psf_cotenancy_stress": r(b_stress_d, 2),
    }


def ind01():
    sf, price = 120_000, 14_500_000
    rent = 7.25 * sf
    reserves = 0.15 * sf
    mgmt_unrecovered = 0.01 * rent
    noi = rent - reserves - mgmt_unrecovered
    loan = 0.60 * price
    ds = annual_debt_service(loan, 0.065, 25)
    # Rollover at month 27: 9 mo downtime, $8.50 market, TI $3.00, LC 6% of 5-yr rent, carry $2.10/SF/yr.
    market = 8.50
    rollover_cost = 3.00 * sf + 0.06 * market * sf * 5 + 2.10 * sf * 9 / 12 + market * sf * 9 / 12
    return {
        "in_place_noi": r(noi),
        "going_in_cap_rate_pct": r(noi / price * 100, 2),
        "loan_amount": r(loan),
        "annual_debt_service": r(ds),
        "dscr": r(noi / ds, 2),
        "debt_yield_pct": r(noi / loan * 100, 2),
        "mark_to_market_pct": r((market / (7.25 * 1.025 ** 2) - 1) * 100, 1),
        "rollover_cost_incl_lost_rent": r(rollover_cost),
        "price_per_sf": r(price / sf, 2),
    }


def dev01():
    units = 120
    land, hard, soft, fin, fee = 3_000_000, 24_000_000, 4_800_000, 2_400_000, 1_000_000
    contingency = 0.05 * hard
    total = land + hard + soft + fin + fee + contingency
    gpr = 1_850 * 12 * units
    vac = 0.05 * gpr
    other = 75 * 12 * units
    egi = gpr - vac + other
    opex = (6_500 + 300) * units
    noi = egi - opex
    yoc = noi / total
    cap = 0.0525
    value = noi / cap
    return {
        "total_project_cost": r(total),
        "cost_per_unit": r(total / units),
        "stabilized_noi": r(noi),
        "yield_on_cost_pct": r(yoc * 100, 2),
        "development_spread_bps": r((yoc - cap) * 10_000),
        "stabilized_value_at_market_cap": r(value),
        "profit_on_cost": r(value - total),
        "yoc_needed_for_150bps_spread_pct": 6.75,
        "noi_needed_for_150bps_spread": r(0.0675 * total),
    }


def cm01():
    payoff = 12_000_000
    exit_fee = 0.005 * payoff
    noi = 1_050_000
    value = noi / 0.075
    rate, amort = 0.0675, 25
    ltv_max = 0.65 * value
    const = annual_debt_service(1.0, rate, amort)
    dscr_max = noi / 1.30 / const
    dy_max = noi / 0.10
    loan = min(ltv_max, dscr_max, dy_max)
    closing = 0.015 * loan
    reserves = 250_000
    gap = payoff + exit_fee + closing + reserves - loan
    return {
        "value": r(value),
        "max_loan_ltv": r(ltv_max),
        "max_loan_dscr": r(dscr_max),
        "max_loan_debt_yield": r(dy_max),
        "binding_constraint": "LTV" if loan == ltv_max else ("DSCR" if loan == dscr_max else "debt yield"),
        "new_loan": r(loan),
        "dscr_at_new_loan": r(noi / annual_debt_service(loan, rate, amort), 2),
        "total_uses": r(payoff + exit_fee + closing + reserves),
        "equity_gap": r(gap),
    }


def mu01():
    # Event hall
    events = 70
    fee = 3_500
    event_rev = events * fee
    event_direct = 0.30 * event_rev
    # Schoolhouse STR
    str_units, adr, occ = 3, 165, 0.55
    str_rev = str_units * 365 * occ * adr
    str_direct = 0.35 * str_rev
    # Rectory LTR unit (owner unit excluded)
    ltr_rev = 1_400 * 12 * 0.95
    # Ghost kitchens
    kitchens, kfee, kocc = 3, 2_800, 0.85
    gk_rev = kitchens * kfee * 12 * kocc
    gk_util = kitchens * 600 * 12 * kocc
    # Property level
    taxes, insurance, common_util, rm, mgmt_pct, reserves = 28_000, 42_000, 18_000, 24_000, 0.05, 15_000
    revenue = event_rev + str_rev + ltr_rev + gk_rev
    direct = event_direct + str_direct + gk_util
    mgmt = mgmt_pct * revenue
    fixed = taxes + insurance + common_util + rm + reserves
    noi = revenue - direct - mgmt - fixed
    price = 1_850_000
    loan = 0.75 * price
    ds = annual_debt_service(loan, 0.0725, 25)
    # Stress: STR permits unavailable, 3 Schoolhouse units go to long-term rental at $1,250/mo, 5% vacancy.
    ltr_alt = 3 * 1_250 * 12 * 0.95
    noi_str_banned = noi - (str_rev - str_direct - mgmt_pct * str_rev) + (ltr_alt - mgmt_pct * ltr_alt)
    # Stress: events -40% (booking or permit shortfall)
    noi_events_down = noi - 0.40 * (event_rev - event_direct - mgmt_pct * event_rev)
    return {
        "event_hall_revenue": r(event_rev),
        "str_revenue": r(str_rev),
        "rectory_ltr_revenue": r(ltr_rev),
        "ghost_kitchen_revenue": r(gk_rev),
        "total_revenue": r(revenue),
        "noi": r(noi),
        "cap_rate_on_price_pct": r(noi / price * 100, 2),
        "loan_amount": r(loan),
        "annual_debt_service": r(ds),
        "dscr": r(noi / ds, 2),
        "event_hall_share_of_revenue_pct": r(event_rev / revenue * 100, 1),
        "noi_if_str_banned": r(noi_str_banned),
        "dscr_if_str_banned": r(noi_str_banned / ds, 2),
        "noi_if_events_down_40pct": r(noi_events_down),
        "dscr_if_events_down_40pct": r(noi_events_down / ds, 2),
    }


def mu02():
    fee = 2_800
    util = 600
    return {
        "annual_license_fee_per_kitchen": fee * 12,
        "utility_cost_share_of_fee_pct": r(util / fee * 100, 1),
        "net_fee_after_utilities_per_kitchen_annual": (fee - util) * 12,
        "fee_forgone_5yr_vs_3pct_bumps": r(sum(fee * 12 * (1.03 ** y - 1) for y in range(5))),
    }


def hosp01():
    keys, days, occ, adr = 100, 365, 0.72, 135
    rooms = keys * days * occ * adr
    other = 0.04 * rooms
    total = rooms + other
    rooms_dept = 0.25 * rooms
    other_dept = 0.60 * other
    undist = 0.24 * total
    franchise = 0.11 * rooms
    taxes, ins = 180_000, 95_000
    noi_seller = total - rooms_dept - other_dept - undist - franchise - taxes - ins
    mgmt = 0.03 * total
    ffe = 0.04 * total
    noi = noi_seller - mgmt - ffe
    price, pip = 11_000_000, 1_500_000
    loan = 7_150_000
    ds = annual_debt_service(loan, 0.075, 25)

    def noi_at(revpar_factor):
        r = rooms * revpar_factor
        o = 0.04 * r
        t = r + o
        und = 0.70 * undist + 0.30 * 0.24 * t  # undistributed 70% fixed, 30% varies with revenue
        return t - 0.25 * r - 0.60 * o - und - 0.11 * r - taxes - ins - 0.03 * t - 0.04 * t, t

    noi_dn, total_dn = noi_at(0.85)
    return {
        "revpar": r(occ * adr, 2),
        "rooms_revenue": r(rooms),
        "total_revenue": r(total),
        "gop": r(total - rooms_dept - other_dept - undist - franchise),
        "noi_as_given_no_mgmt_no_ffe": r(noi_seller),
        "management_fee_3pct": r(mgmt),
        "ffe_reserve_4pct": r(ffe),
        "underwritten_noi": r(noi),
        "cap_rate_on_price_pct": r(noi / price * 100, 2),
        "price_per_key": r(price / keys),
        "all_in_per_key_with_pip": r((price + pip) / keys),
        "annual_debt_service": r(ds),
        "dscr": r(noi / ds, 2),
        "debt_yield_pct": r(noi / loan * 100, 2),
        "noi_revpar_down_15pct": r(noi_dn),
        "dscr_revpar_down_15pct": r(noi_dn / ds, 2),
        "flow_through_pct": r((noi - noi_dn) / (total - total_dn) * 100, 1),
    }


def str01():
    units, occ, adr, stay = 3, 0.55, 165, 2.5
    nights = units * 365 * occ
    room = nights * adr
    stays = nights / stay
    clean_fee = stays * 85
    platform = 0.155 * (room + clean_fee)
    license_fee = 0.03 * room
    cleaning = stays * 70
    supplies = nights * 8
    utilities = units * 250 * 12
    software = units * 40 * 12
    insurance = units * 1_800
    repairs = 0.06 * room
    manager = 0.20 * room
    opex_given = cleaning + supplies + utilities + software + insurance + repairs + manager
    noi_given = room + clean_fee - platform - opex_given
    noi = noi_given - license_fee
    ltr_rev = units * 1_250 * 12 * 0.95
    ltr_opex = 0.08 * ltr_rev + units * 900 + 0.08 * ltr_rev
    ltr_noi = ltr_rev - ltr_opex

    def noi_case(o, a, fee=0.155):
        n = units * 365 * o
        rm = n * a
        st = n / stay
        cf = st * 85
        return (rm + cf - fee * (rm + cf) - 0.03 * rm - st * 70 - n * 8 - utilities - software
                - insurance - 0.06 * rm - 0.20 * rm)

    return {
        "nights_sold": r(nights, 1),
        "room_revenue": r(room),
        "stays": r(stays, 1),
        "cleaning_fees_collected": r(clean_fee),
        "platform_fee": r(platform),
        "str_license_fee_3pct": r(license_fee),
        "str_noi_as_given": r(noi_given),
        "str_noi_with_license_fee": r(noi),
        "ltr_noi": r(ltr_noi),
        "str_premium_over_ltr": r(noi - ltr_noi),
        "noi_occ_down_10pts": r(noi_case(occ - 0.10, adr)),
        "noi_adr_down_10pct": r(noi_case(occ, adr * 0.9)),
        "average_stay_nights": stay,
    }


def evt01():
    slots = [  # (slots, fill, fee, weekend)
        (20, 0.90, 4_500, True),
        (32, 0.50, 3_000, True),
        (52, 0.25, 2_200, True),
        (52, 0.25, 1_800, True),
    ]
    weekday_events, weekday_fee = 20, 900

    def model(scale=1.0):
        ev = sum(s * f for s, f, _, _ in slots) * scale
        wk = sum(s * f for s, f, _, w in slots if w) * scale
        rev = sum(s * f * fee for s, f, fee, _ in slots) * scale + weekday_events * scale * weekday_fee
        events = ev + weekday_events * scale
        direct = 0.22 * rev
        security = 350 * wk
        cards = 0.03 * rev
        fixed = 18_000 + 14_000 + 12_000 + 3_000
        mgmt = 0.08 * rev
        return events, rev, rev - direct - security - cards - fixed - mgmt

    events, rev, noi = model()
    _, rev40, noi40 = model(0.60)
    contrib_per_event = (noi + 47_000) / events
    return {
        "events": r(events),
        "event_revenue": r(rev),
        "average_fee_per_event": r(rev / events),
        "event_noi": r(noi),
        "event_noi_margin_pct": r(noi / rev * 100, 1),
        "event_noi_bookings_down_40pct": r(noi40),
        "breakeven_events": r(47_000 / contrib_per_event, 1),
        "peak_saturday_fee_vs_knot_avg_pct": r(4_500 / 12_900 * 100, 1),
    }


CASES = {
    "mf-01-garden-acquisition": mf01,
    "off-01-renew-vs-trade-out": off01,
    "ret-01-inline-ner-comparison": ret01,
    "ind-01-single-tenant-warehouse": ind01,
    "dev-01-multifamily-yield-on-cost": dev01,
    "cm-01-retail-refi-gap": cm01,
    "mu-01-abbey-mixed-use-underwrite": mu01,
    "mu-02-abbey-ghost-kitchen-license": mu02,
    "hosp-01-select-service-hotel": hosp01,
    "str-01-abbey-schoolhouse-str": str01,
    "evt-01-abbey-event-hall": evt01,
}


def close(a, b):
    if isinstance(a, str) or isinstance(b, str) or a is None or b is None:
        return a == b
    return abs(a - b) <= max(0.011, abs(b) * 1e-6)


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--write", action="store_true")
    g.add_argument("--check", action="store_true")
    args = ap.parse_args()
    bad = 0
    for case, fn in CASES.items():
        nums = fn()
        path = os.path.join(CASES_DIR, case, "expected.json")
        if not (args.write or args.check):
            print(f"== {case}")
            for k, v in nums.items():
                print(f"  {k}: {v}")
            continue
        if not os.path.isfile(path):
            print(f"missing {os.path.relpath(path, REPO_ROOT)}")
            bad += 1
            continue
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
        if args.write:
            old = {n["id"]: n for n in data.get("numbers", [])}
            new = []
            for k, v in nums.items():
                entry = dict(old.get(k, {"id": k, "tolerance_pct": 1.0}))
                entry["value"] = v
                new.append(entry)
            data["numbers"] = new
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(data, fh, indent=2)
                fh.write("\n")
        else:
            have = {n["id"]: n.get("value") for n in data.get("numbers", [])}
            for k, v in nums.items():
                if k not in have or not close(have[k], v):
                    print(f"{case}: {k} expected.json={have.get(k)} computed={v}")
                    bad += 1
            for k in have:
                if k not in nums:
                    print(f"{case}: {k} in expected.json but not computed")
                    bad += 1
    if args.check:
        print("Eval numbers match." if not bad else f"{bad} mismatch(es).")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
