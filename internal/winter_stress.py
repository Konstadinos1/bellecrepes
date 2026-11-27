"""Winter survival stress test: Path 1 shop-in-shop, month-by-month, Quebec seasonality.

Sources: prompt baseline (Path 1 fixed $7,272/mo, CAPEX mid $22.7K, checks $16.50 AM / $12.44 PM,
Jan EBITDA +$8,610). Seasonality indices are ESTIMATES anchored to the prompt's January datum.
"""

FIXED_MONTHLY = 7272.0
CAPEX_MID = 22700.0
CHECK_AM = 16.50
CHECK_PM = 12.44
FC_PCT = 0.225
DELIVERY_SHARE = 0.20
APP_COMMISSION = 0.28
APP_MARKUP = 1.20
BASE_ORDERS = 63.0
DAYS = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

# month: (dessert index, breakfast index). May = 100 baseline. ESTIMATE.
SEASON = {
    1: (0.38, 0.78), 2: (0.42, 0.80), 3: (0.55, 0.88), 4: (0.70, 0.95),
    5: (1.00, 1.00), 6: (1.25, 1.02), 7: (1.40, 1.05), 8: (1.35, 1.03),
    9: (1.00, 1.00), 10: (0.72, 0.97), 11: (0.50, 0.90), 12: (0.55, 0.92),
}


def month_ebitda(month: int, base_orders: float = BASE_ORDERS, am_share: float = 0.45,
                 flex: float = 0.55) -> tuple[float, float, float, float]:
    """Return (orders/day, revenue/day, cost/day, ebitda/day) for one month."""
    dessert_idx, breakfast_idx = SEASON[month]
    pm_orders = base_orders * (1 - am_share) * dessert_idx
    am_orders = base_orders * am_share * breakfast_idx
    orders = am_orders + pm_orders

    rev_instore = am_orders * CHECK_AM + pm_orders * (1 - DELIVERY_SHARE) * CHECK_PM
    rev_app = pm_orders * DELIVERY_SHARE * CHECK_PM * APP_MARKUP * (1 - APP_COMMISSION)
    revenue = rev_instore + rev_app

    cogs = (am_orders * CHECK_AM + pm_orders * CHECK_PM) * FC_PCT
    fixed_part = FIXED_MONTHLY * (1 - flex) / 30.4
    labour_part = FIXED_MONTHLY * flex * (orders / base_orders) / 30.4
    cost = cogs + fixed_part + labour_part
    return orders, revenue, cost, revenue - cost


def break_even(month: int, am_share: float) -> float:
    """Bisect the daily order count where EBITDA = 0."""
    lo, hi = 0.0, 400.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if month_ebitda(month, base_orders=mid, am_share=am_share)[3] > 0:
            hi = mid
        else:
            lo = mid
    return hi


def main() -> None:
    print(f"{'M':>2} {'orders/d':>9} {'revenue/mo':>11} {'cost/mo':>10} {'EBITDA/mo':>10} {'cum':>9}")
    cumulative = -CAPEX_MID
    annual = 0.0
    for m in range(1, 13):
        orders, rev, cost, eb = month_ebitda(m)
        eb_month, rev_month, cost_month = eb * DAYS[m], rev * DAYS[m], cost * DAYS[m]
        cumulative += eb_month
        annual += eb_month
        print(f"{m:>2} {orders:>9.1f} {rev_month:>11,.0f} {cost_month:>10,.0f} {eb_month:>10,.0f} {cumulative:>9,.0f}")
    print(f"\nAnnual EBITDA: {annual:,.0f}   (prompt claim: +144,200)")

    print("\nJanuary daily break-even by AM mix:")
    for share in (0.45, 0.35, 0.25, 0.15):
        print(f"  AM share {share:.0%}: {break_even(1, share):.1f} orders/day")

    print("\nBaseline dessert-only in January (claimed break-even 13.0/d year-round):")
    for base in (20, 30, 40, 50, 63):
        jan_orders = base * SEASON[1][0]
        rev = jan_orders * CHECK_PM
        cost = rev * 0.20 + 3357 / 30.4
        print(f"  peak {base}/d -> Jan {jan_orders:.1f}/d: rev {rev:,.0f}/d  EBITDA/day {rev - cost:,.0f}")

    print("\nPeak-season break-even check (July):")
    print(f"  Path 1 July break-even: {break_even(7, 0.45):.1f} orders/day")


if __name__ == "__main__":
    main()
