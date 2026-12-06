"""Focused, offline behavioral checks for parse_delay."""

import unittest

from parse_delay import parse_delay


class ParseDelayTests(unittest.TestCase):
    def test_none_returns_integer_zero(self):
        result = parse_delay(None)
        self.assertEqual(result, 0)
        self.assertIs(type(result), int)

    def test_all_values_in_inclusive_range(self):
        for expected in range(3601):
            with self.subTest(value=expected):
                result = parse_delay(str(expected))
                self.assertEqual(result, expected)
                self.assertIs(type(result), int)

    def test_surrounding_whitespace_and_zero_prefixes(self):
        cases = [
            ("ascii_whitespace", " \t\n\r\f\v0042 \t\n", 42),
            ("unicode_whitespace", "\u00a0\u20033600\u2003\u00a0", 3600),
            ("zero", "00000", 0),
            ("long_zero", "0" * 10000, 0),
            ("long_prefix", "0" * 10000 + "3600", 3600),
        ]
        for label, value, expected in cases:
            with self.subTest(case=label):
                result = parse_delay(value)
                self.assertEqual(result, expected)
                self.assertIs(type(result), int)

    def test_string_subclasses_are_accepted(self):
        class Text(str):
            pass

        self.assertEqual(parse_delay(Text(" 12 ")), 12)

    def test_invalid_strings_raise_value_error(self):
        cases = [
            "", " \t\n", "+1", "-1", "-0", "1_0", "1.0", "1e2",
            "0x10", "1 2", "1\t2", "12\n3", "abc", "1\x00",
            "\u0661", "\uff11", "\u00b2", "\u2460", "1\u0662", "\u200b1",
        ]
        for value in cases:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    parse_delay(value)

    def test_out_of_range_strings_raise_value_error(self):
        cases = [
            ("just_above", "3601"),
            ("four_digits", "9999"),
            ("five_digits", "10000"),
            ("zero_prefix", "0003601"),
            ("whitespace", " \t3601\n"),
            ("long_number", "9" * 10000),
            ("long_prefix", "0" * 10000 + "3601"),
        ]
        for label, value in cases:
            with self.subTest(case=label):
                with self.assertRaises(ValueError):
                    parse_delay(value)

    def test_non_strings_raise_type_error(self):
        class Convertible:
            def __int__(self):
                return 12

            def __str__(self):
                return "12"

        cases = [
            False, True, 0, 12, 3600, -1, 0.0, 1.25, 1 + 0j,
            b"12", bytearray(b"12"), memoryview(b"12"), [], (), {}, set(),
            object(), Convertible(),
        ]
        for value in cases:
            with self.subTest(type=type(value).__name__, value=repr(value)):
                with self.assertRaises(TypeError):
                    parse_delay(value)


if __name__ == "__main__":
    unittest.main()
