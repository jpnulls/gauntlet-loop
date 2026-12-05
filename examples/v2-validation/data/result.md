# Paid-order calculation

- **Unique paid orders: 5**
- **Total paid: $40.25 USD**
- **Mean paid: $8.05 USD per order**

Count only `status=paid`; remove exact duplicate rows for the same order; convert cents to USD before summation. Zero and negative paid amounts remain valid orders in the denominator.

| Order | Paid USD |
| --- | ---: |
| A01 | 12.5 |
| A02 | 20 |
| A04 | 0 |
| A05 | 9.75 |
| A07 | -2 |

Reconciliation: $12.50 + $20.00 + $0.00 + $9.75 − $2.00 = **$40.25**; $40.25 ÷ 5 = **$8.05**. The two duplicate paid rows are removed; refunded and pending rows are excluded.

Reproduce from this folder with Python 3 (standard library only):

```bash
python3 calculation.py transactions.csv
```

The script uses Decimal arithmetic and rounds the final mean to two decimal places.
