# Madrid Rental Cost Calculator

马德里租房真实成本计算器：把中介费等一次性费用摊到租期里，算出第一年的真实月均成本。

Headline rent can be misleading. A flat advertised at €1,000/month with a
€1,125.30 agency fee actually costs about **€1,094/month** over the first
year — more than a €1,075/month flat with no fee. This small tool makes
that comparison explicit before you sign anything.

## Usage

No dependencies; Python 3.10+.

    python3 rental_cost.py --rent 1000 --agency-fee 1125.30 --deposit-months 1
    python3 rental_cost.py --rent 1075 --budget 1200

Output:

    Advertised rent:        EUR 1,000.00/month
    Agency fee (one-off):   EUR 1,125.30
    Other one-off costs:    EUR 0.00
    Deposit (refundable):   EUR 1,000.00
    Cash needed at signing: EUR 3,125.30
    Total over 12 months:   EUR 13,125.30
    Effective monthly cost: EUR 1,093.77/month

## What it calculates

- **Cash needed at signing** — first month + deposit + one-off fees.
- **Effective monthly cost** — rent plus non-refundable one-off fees spread
  over the term (default 12 months, `--months` to change).
- The deposit is treated as refundable, so it affects upfront cash but not
  the effective monthly cost.
- Optional `--budget` check against your monthly ceiling.

## Tests

    python3 -m unittest test_rental_cost

## License

MIT
