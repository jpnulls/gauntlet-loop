# Billing order summary

`summarize_orders.py` provides `summarize_orders(rows)` for Python 3.10+ with standard-library dependencies only. Import it with `from summarize_orders import summarize_orders`.

The function consumes an iterable once, counts every row, and keeps the first **valid** occurrence of each id. A malformed row never reserves an id. Later malformed occurrences are rejected; later valid occurrences count as duplicates. Only unique paid orders contribute integer cents to the total. Unique pending orders increment `pending_count`.

## Reproduce

From this directory, run:

```sh
python3 -m unittest -v test_summarize_orders.py
```

## Example

```python
rows = [
    {"id": "a", "amount_cents": 125, "currency": "USD", "status": "paid"},
    {"id": "b", "amount_cents": 900, "currency": "USD", "status": "pending"},
    {"id": "a", "amount_cents": 999, "currency": "USD", "status": "paid"},
]
assert summarize_orders(rows) == {
    "input_count": 3, "unique_count": 2, "duplicate_count": 1,
    "rejected_count": 0, "paid_count": 1, "pending_count": 1,
    "total_cents": 125, "errors": [],
}
```

## Explicit policies

IDs are case-sensitive and retained exactly; a whitespace-only string is nonempty and therefore valid. Extra fields are ignored. An invalid row produces one error at its zero-based input index, using the first invalid field in id, amount, currency, status order. Reasons identify fields without copying input values. Empty input returns all seven numeric values as zero and `errors` as an empty list.

Inputs are not mutated. Memory grows with valid unique ids and rejected-row errors. Invalid row values are handled locally; failures raised by the input iterator or malicious custom object methods are outside the malformed-field contract. No external service, user interface, or publication is involved.

## Review boundary

The requested one-candidate, four-minute quality run uses four distinct controller review passes because independent worker slots were unavailable. These passes are not independent reviewers. Recorded scores, timings, and the deterministic gate outcome are stored separately in `.proofcraft/backend-1/`.
