"""Summarize USD orders without losing integer-cent precision."""

from collections.abc import Iterable
from typing import TypedDict


class RowError(TypedDict):
    index: int
    reason: str


class OrderSummary(TypedDict):
    input_count: int
    unique_count: int
    duplicate_count: int
    rejected_count: int
    paid_count: int
    pending_count: int
    total_cents: int
    errors: list[RowError]


def summarize_orders(rows: Iterable[object]) -> OrderSummary:
    """Count every row, keeping the first valid occurrence of each order id.

    Required fields are id (nonempty str), amount_cents (nonnegative int,
    excluding bool), currency (exactly "USD"), and status ("paid" or
    "pending"). IDs are case-sensitive and are not stripped or normalized.
    Additional fields are ignored. Inputs are neither modified nor buffered.

    A malformed row yields one indexed error for its first invalid field,
    checked in the order above; even a previously seen id is validated first.
    Malformed rows never reserve ids. Only valid repeats count as duplicates.
    Exceptions raised by the input iterator itself propagate to the caller.
    """
    summary: OrderSummary = {
        "input_count": 0,
        "unique_count": 0,
        "duplicate_count": 0,
        "rejected_count": 0,
        "paid_count": 0,
        "pending_count": 0,
        "total_cents": 0,
        "errors": [],
    }
    seen: set[str] = set()
    for index, row in enumerate(rows):
        summary["input_count"] += 1
        reason = None
        if not isinstance(row, dict):
            reason = "row must be a dict"
        else:
            order_id = row.get("id")
            amount = row.get("amount_cents")
            currency = row.get("currency")
            status = row.get("status")
            if not isinstance(order_id, str) or not order_id:
                reason = "id must be a nonempty string"
            elif isinstance(amount, bool) or not isinstance(amount, int) or amount < 0:
                reason = "amount_cents must be a nonnegative integer (not bool)"
            elif not isinstance(currency, str) or currency != "USD":
                reason = 'currency must be exactly "USD"'
            elif not isinstance(status, str) or status not in ("paid", "pending"):
                reason = 'status must be "paid" or "pending"'
        if reason is not None:
            summary["rejected_count"] += 1
            summary["errors"].append({"index": index, "reason": reason})
            continue
        if order_id in seen:
            summary["duplicate_count"] += 1
            continue
        seen.add(order_id)
        summary["unique_count"] += 1
        if status == "paid":
            summary["paid_count"] += 1
            summary["total_cents"] += amount
        else:
            summary["pending_count"] += 1
    return summary
