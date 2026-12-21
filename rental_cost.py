#!/usr/bin/env python3
"""Calculate the true first-year cost of a long-term rental.

Headline rent often hides one-off agency fees, so a flat advertised at
EUR 1,000/month can cost more over the first year than one advertised at
EUR 1,075/month with no fee. This tool makes that comparison explicit.

Examples:
    python3 rental_cost.py --rent 1000 --agency-fee 1125.30 --deposit-months 1
    python3 rental_cost.py --rent 1075 --deposit-months 1 --budget 1200
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass


@dataclass(frozen=True)
class RentalCost:
    rent: float
    agency_fee: float
    deposit: float
    other_one_off: float
    months: int

    @property
    def one_off_total(self) -> float:
        """Non-refundable one-off costs (deposit excluded: it is refundable)."""
        return self.agency_fee + self.other_one_off

    @property
    def upfront(self) -> float:
        """Cash needed at signing: first month + deposit + one-off costs."""
        return self.rent + self.deposit + self.one_off_total

    @property
    def total_over_term(self) -> float:
        """Rent over the term plus non-refundable one-off costs."""
        return self.rent * self.months + self.one_off_total

    @property
    def effective_monthly(self) -> float:
        """True average monthly cost once one-off fees are spread out."""
        return self.total_over_term / self.months


def calculate(
    rent: float,
    agency_fee: float = 0.0,
    deposit_months: float = 1.0,
    other_one_off: float = 0.0,
    months: int = 12,
) -> RentalCost:
    if rent <= 0:
        raise ValueError("rent must be positive")
    if agency_fee < 0 or other_one_off < 0 or deposit_months < 0:
        raise ValueError("fees and deposit cannot be negative")
    if months <= 0:
        raise ValueError("months must be positive")
    return RentalCost(
        rent=rent,
        agency_fee=agency_fee,
        deposit=rent * deposit_months,
        other_one_off=other_one_off,
        months=months,
    )


def format_report(cost: RentalCost, budget: float | None = None) -> str:
    lines = [
        f"Advertised rent:        EUR {cost.rent:,.2f}/month",
        f"Agency fee (one-off):   EUR {cost.agency_fee:,.2f}",
        f"Other one-off costs:    EUR {cost.other_one_off:,.2f}",
        f"Deposit (refundable):   EUR {cost.deposit:,.2f}",
        f"Cash needed at signing: EUR {cost.upfront:,.2f}",
        f"Total over {cost.months} months:   EUR {cost.total_over_term:,.2f}",
        f"Effective monthly cost: EUR {cost.effective_monthly:,.2f}/month",
    ]
    if budget is not None:
        verdict = "within" if cost.effective_monthly <= budget else "over"
        lines.append(
            f"Budget check: effective cost is {verdict} "
            f"EUR {budget:,.2f}/month"
        )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate the true first-year cost of a rental."
    )
    parser.add_argument("--rent", type=float, required=True,
                        help="monthly rent in EUR")
    parser.add_argument("--agency-fee", type=float, default=0.0,
                        help="one-off agency fee incl. tax, in EUR")
    parser.add_argument("--deposit-months", type=float, default=1.0,
                        help="deposit expressed in months of rent")
    parser.add_argument("--other-one-off", type=float, default=0.0,
                        help="other non-refundable one-off costs, in EUR")
    parser.add_argument("--months", type=int, default=12,
                        help="term to spread one-off costs over")
    parser.add_argument("--budget", type=float, default=None,
                        help="monthly budget to check the effective cost against")
    args = parser.parse_args()

    cost = calculate(
        rent=args.rent,
        agency_fee=args.agency_fee,
        deposit_months=args.deposit_months,
        other_one_off=args.other_one_off,
        months=args.months,
    )
    print(format_report(cost, budget=args.budget))


if __name__ == "__main__":
    main()
