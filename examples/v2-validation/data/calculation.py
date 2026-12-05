#!/usr/bin/env python3
"""Calculate the requested paid-order metrics using only the standard library."""
import csv
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import sys


def calculate(path):
    orders = {}
    exact_rows = set()
    input_rows = paid_rows = duplicate_rows = 0
    with Path(path).open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ['order_id', 'amount', 'unit', 'status']:
            raise ValueError('Expected columns: order_id,amount,unit,status')
        for row in reader:
            input_rows += 1
            if row['status'] != 'paid':
                continue
            paid_rows += 1
            exact = tuple(row[name] for name in reader.fieldnames)
            if exact in exact_rows:
                duplicate_rows += 1
                continue
            exact_rows.add(exact)
            order_id = row['order_id']
            if not order_id or order_id in orders:
                raise ValueError('Missing order ID or conflicting paid rows for one order')
            amount = Decimal(row['amount'])
            if not amount.is_finite():
                raise ValueError('Amount must be finite')
            if row['unit'] == 'cents':
                amount /= Decimal(100)
            elif row['unit'] != 'USD':
                raise ValueError('Unsupported amount unit')
            orders[order_id] = amount
    count = len(orders)
    total = sum(orders.values(), Decimal(0))
    mean = (total / count).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP) if count else None
    return {'input_rows': input_rows, 'paid_rows_before_deduplication': paid_rows,
            'duplicate_paid_rows_removed': duplicate_rows, 'unique_paid_orders': count,
            'total_paid_usd': str(total), 'mean_paid_usd': str(mean) if mean is not None else None,
            'orders_usd': {key: str(value) for key, value in orders.items()}}


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('transactions.csv')
    print(json.dumps(calculate(path), indent=2))
