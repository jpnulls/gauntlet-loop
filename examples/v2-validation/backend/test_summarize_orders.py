"""Run with: python3 -m unittest -v test_summarize_orders.py"""

import copy
import unittest

from summarize_orders import summarize_orders


def order(order_id="a", amount=100, status="paid", currency="USD"):
    return {"id": order_id, "amount_cents": amount, "currency": currency, "status": status}


class SummaryTests(unittest.TestCase):
    def assert_accounting(self, result):
        self.assertEqual(result["input_count"], result["unique_count"] + result["duplicate_count"] + result["rejected_count"])
        self.assertEqual(result["unique_count"], result["paid_count"] + result["pending_count"])
        self.assertEqual(result["rejected_count"], len(result["errors"]))

    def test_empty_has_exact_output_schema(self):
        self.assertEqual(summarize_orders([]), {
            "input_count": 0, "unique_count": 0, "duplicate_count": 0,
            "rejected_count": 0, "paid_count": 0, "pending_count": 0,
            "total_cents": 0, "errors": []})

    def test_mixed_batch_reconciles_and_preserves_first_valid(self):
        rows = [order("a", 125), order("b", 900, "pending"),
                order("a", 999), order("c", True), order("c", 75),
                order("b", 900), order("a", -1), order("d", 50, currency="EUR")]
        self.assertEqual(summarize_orders(rows), {
            "input_count": 8, "unique_count": 3, "duplicate_count": 2,
            "rejected_count": 3, "paid_count": 2, "pending_count": 1,
            "total_cents": 200, "errors": [
                {"index": 3, "reason": "amount_cents must be a nonnegative integer (not bool)"},
                {"index": 6, "reason": "amount_cents must be a nonnegative integer (not bool)"},
                {"index": 7, "reason": 'currency must be exactly "USD"'}]})
        self.assert_accounting(summarize_orders(rows))

    def test_first_pending_blocks_later_paid_and_first_paid_blocks_pending(self):
        result = summarize_orders([order("a", 1, "pending"), order("a", 100),
                                   order("b", 25), order("b", 90, "pending")])
        self.assertEqual((result["total_cents"], result["paid_count"], result["pending_count"], result["duplicate_count"]), (25, 1, 1, 2))
        self.assert_accounting(result)

    def test_invalid_values_are_rejected_without_stopping_or_reserving_id(self):
        invalid = {
            "id": [None, "", 1, True, [], {}],
            "amount_cents": [None, -1, True, False, 1.0, "100", [], {}],
            "currency": [None, "EUR", "usd", "USD ", 1, [], {}],
            "status": [None, "PAID", "cancelled", "paid ", 1, [], {}],
        }
        for field, values in invalid.items():
            for value in values:
                with self.subTest(field=field, value=value):
                    bad = order()
                    bad[field] = value
                    result = summarize_orders([bad, order()])
                    self.assertEqual((result["input_count"], result["unique_count"], result["duplicate_count"], result["rejected_count"], result["total_cents"]), (2, 1, 0, 1, 100))
                    self.assertEqual(result["errors"][0]["index"], 0)
                    self.assertIn(field, result["errors"][0]["reason"])
                    self.assert_accounting(result)

    def test_each_missing_required_field_is_rejected(self):
        for field in order():
            with self.subTest(field=field):
                bad = order()
                del bad[field]
                result = summarize_orders([bad, order()])
                self.assertEqual(result["rejected_count"], 1)
                self.assertEqual(result["total_cents"], 100)
                self.assertIn(field, result["errors"][0]["reason"])

    def test_nondict_rows_and_multiple_invalid_fields_use_one_error(self):
        result = summarize_orders([None, [], "row", {}, order()])
        self.assertEqual([error["index"] for error in result["errors"]], [0, 1, 2, 3])
        self.assertEqual(result["errors"][-1]["reason"], "id must be a nonempty string")
        self.assertEqual(result["total_cents"], 100)
        self.assert_accounting(result)

    def test_zero_and_arbitrarily_large_integer_cents_are_exact(self):
        huge = 10 ** 100 + 1
        result = summarize_orders([order("zero", 0), order("huge", huge), order("two", 2)])
        self.assertEqual(result["total_cents"], huge + 2)
        self.assertIs(type(result["total_cents"]), int)
        self.assertEqual(result["paid_count"], 3)

    def test_generator_input_and_no_mutation(self):
        rows = [order("a", 10), {**order("b", 20), "extra": [1, 2]}]
        before = copy.deepcopy(rows)
        result = summarize_orders(row for row in rows)
        self.assertEqual(result["total_cents"], 30)
        self.assertEqual(rows, before)
        self.assert_accounting(result)

    def test_ids_are_case_sensitive_nonempty_and_not_normalized(self):
        result = summarize_orders([order("a"), order("A"), order(" "), order(" a")])
        self.assertEqual(result["unique_count"], 4)
        self.assertEqual(result["rejected_count"], 0)

    def test_all_rejected_and_independent_calls(self):
        result = summarize_orders([order(amount=False), order(status="failed")])
        self.assertEqual(result["total_cents"], 0)
        self.assertEqual(result["unique_count"], 0)
        self.assert_accounting(result)
        self.assertEqual(summarize_orders([order()])["unique_count"], 1)
        self.assertEqual(summarize_orders([order()])["unique_count"], 1)

    def test_iterator_failure_propagates(self):
        def broken():
            yield order()
            raise RuntimeError("input unavailable")
        with self.assertRaisesRegex(RuntimeError, "input unavailable"):
            summarize_orders(broken())


if __name__ == "__main__":
    unittest.main()
