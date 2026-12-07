"""
Dutch statutory commercial interest (wettelijke handelsrente, art. 6:119a BW)
and statutory collection costs (buitengerechtelijke incassokosten, art. 6:96 BW)
for a late B2B invoice under Dutch law.

Estimate only, not legal advice. Days are divided by 365, interest is simple
within each year and compounded once per full year of delay (art. 6:119a lid 2 jo. 6:119 lid 2 BW).
Rates: Rijksoverheid, "Hoe hoog is de wettelijke rente?" (checked 15 Nov 2026).
Online calculator with the same rules: https://thredfi.com/nl/tools/wettelijke-handelsrente-berekenen/
"""
from datetime import date, timedelta
from decimal import Decimal, ROUND_HALF_UP

# (start date, annual rate in %) for wettelijke handelsrente; each rate runs until the next start date.
RATES = [
    (date(2016, 1, 1), Decimal("8.05")),
    (date(2016, 7, 1), Decimal("8.00")),
    (date(2023, 1, 1), Decimal("10.50")),
    (date(2023, 7, 1), Decimal("12.00")),
    (date(2024, 1, 1), Decimal("12.50")),
    (date(2024, 7, 1), Decimal("12.25")),
    (date(2025, 1, 1), Decimal("11.15")),
    (date(2025, 7, 1), Decimal("10.15")),
    (date(2026, 1, 1), Decimal("10.15")),
    (date(2026, 7, 1), Decimal("10.40")),
]

# Staffel buitengerechtelijke incassokosten: (band width in EUR, percentage). Minimum EUR 40, maximum EUR 6,775.
BIK_STAFFEL = [
    (Decimal("2500"), Decimal("15")),
    (Decimal("2500"), Decimal("10")),
    (Decimal("5000"), Decimal("5")),
    (Decimal("190000"), Decimal("1")),
    (None, Decimal("0.5")),
]
CENT = Decimal("0.01")


def _rate_on(day: date) -> Decimal:
    rate = None
    for start, pct in RATES:
        if day >= start:
            rate = pct
    if rate is None:
        raise ValueError(f"No rate in table for {day}")
    return rate


def handelsrente(principal: Decimal, due_date: date, paid_date: date) -> Decimal:
    """Interest from the day after due_date up to and including paid_date."""
    principal = Decimal(principal)
    total_interest = Decimal("0")
    year_interest = Decimal("0")
    day = due_date + timedelta(days=1)
    days_in_year = 0
    while day <= paid_date:
        year_interest += principal * _rate_on(day) / Decimal(100) / Decimal(365)
        days_in_year += 1
        if days_in_year == 365:  # compound once per full year of delay
            principal += year_interest
            total_interest += year_interest
            year_interest = Decimal("0")
            days_in_year = 0
        day += timedelta(days=1)
    return (total_interest + year_interest).quantize(CENT, ROUND_HALF_UP)


def incassokosten(principal: Decimal) -> Decimal:
    """Statutory collection costs per the staffel (the EUR 40 is the floor, not an extra)."""
    remaining = Decimal(principal)
    cost = Decimal("0")
    for width, pct in BIK_STAFFEL:
        part = remaining if width is None else min(remaining, width)
        cost += part * pct / Decimal(100)
        remaining -= part
        if remaining <= 0:
            break
    return max(Decimal("40"), min(cost, Decimal("6775"))).quantize(CENT, ROUND_HALF_UP)


if __name__ == "__main__":
    amount = Decimal("5000.00")
    rente = handelsrente(amount, date(2026, 3, 31), date(2026, 10, 31))
    bik = incassokosten(amount)
    print(f"Wettelijke handelsrente: EUR {rente}")   # EUR 301.76
    print(f"Incassokosten:           EUR {bik}")     # EUR 625.00
    print(f"Totale vordering:        EUR {amount + rente + bik}")
