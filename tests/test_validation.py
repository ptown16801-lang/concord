"""Tests for the shared input checks ported from src/validation.js."""

import unittest

from concord.validation import (
    attributable,
    blank,
    canonical_timestamp,
    dense_array,
    is_safe_integer,
    utf16_length,
    utf16_sort_key,
)


class AttributableTest(unittest.TestCase):
    def test_rejects_every_c0_del_and_c1_control(self):
        # Carried over from the JON-315 P3 identifier test in test/bootstrap-impeachment.test.js.
        for point in [*range(32), *range(127, 160)]:
            with self.subTest(point=f"U+{point:04x}"):
                self.assertFalse(attributable(f"a{chr(point)}b"))

    def test_accepts_plain_identifiers(self):
        for good in ["a", "ordinary-1", "court 1", "x" * 256, "\u540d\u524d", "a\u200bb"]:
            with self.subTest(value=good):
                self.assertTrue(attributable(good))

    def test_rejects_half_a_surrogate_pair(self):
        self.assertFalse(attributable("x\ud800"))
        self.assertFalse(attributable("\udc00x"))
        self.assertTrue(attributable("x\U0001f600"))

    def test_rejects_non_strings_and_empty(self):
        for bad in ["", None, 1, True, b"id", ["id"], {"id": 1}]:
            with self.subTest(value=bad):
                self.assertFalse(attributable(bad))

    def test_trims_what_javascript_trims(self):
        # U+FEFF is trimmed by JavaScript but not by Python's str.strip.
        for space in [" ", "\u00a0", "\u1680", "\u2003", "\u2028", "\u2029", "\u202f", "\u205f", "\u3000", "\ufeff"]:
            with self.subTest(space=f"U+{ord(space):04x}"):
                self.assertFalse(attributable(space + "id"))
                self.assertFalse(attributable("id" + space))
                self.assertTrue(attributable("i" + space + "d"))

    def test_length_is_counted_in_utf16_code_units(self):
        emoji = "\U0001f600"  # one character in Python, two code units in JavaScript
        self.assertEqual(utf16_length(emoji), 2)
        self.assertTrue(attributable(emoji * 128))
        self.assertFalse(attributable(emoji * 128 + "a"))
        self.assertFalse(attributable("x" * 257))


class HelperTest(unittest.TestCase):
    def test_sort_key_gives_javascript_order(self):
        # JavaScript compares UTF-16 code units, so the emoji (stored as D83D DE00)
        # sorts before U+FF5E. Python compares code points and puts it after.
        values = ["\uff5e", "\U0001f600", "b", "a", "B"]
        self.assertEqual(sorted(values, key=utf16_sort_key), ["B", "a", "b", "\U0001f600", "\uff5e"])
        self.assertEqual(sorted(values), ["B", "a", "b", "\uff5e", "\U0001f600"])

    def test_blank_matches_javascript_trim(self):
        for empty in ["", " ", "\t\n", "\u00a0\u3000", "\ufeff"]:
            self.assertTrue(blank(empty))
        # U+0085 and U+200B are not whitespace to JavaScript's trim.
        for not_empty in ["a", " a ", "\u0085", "\u200b"]:
            self.assertFalse(blank(not_empty))

    def test_canonical_timestamp_accepts_one_form_only(self):
        self.assertTrue(canonical_timestamp("2026-09-16T12:00:00.000Z"))
        self.assertTrue(canonical_timestamp("2024-02-29T23:59:59.999Z"))
        for bad in ["2026-09-16", "2026-09-16T12:00:00Z", "2026-09-16T12:00:00.000+00:00", "2026-09-16 12:00:00.000Z",
                    "2026-02-30T12:00:00.000Z", "2026-09-16T24:00:00.000Z", "2026-09-16T12:00:00.000Z\n",
                    "\u0662\u0660\u0662\u0666-09-16T12:00:00.000Z", "0000-01-01T00:00:00.000Z", None, 0, 1789000000000]:
            with self.subTest(bad=bad):
                self.assertFalse(canonical_timestamp(bad))

    def test_dense_array_is_a_list(self):
        self.assertTrue(dense_array([]))
        self.assertTrue(dense_array([1, None]))
        for bad in [None, (), "ab", {"0": 1}, {1, 2}]:
            self.assertFalse(dense_array(bad))

    def test_safe_integer_refuses_bools_floats_and_overflow(self):
        self.assertTrue(is_safe_integer(0))
        self.assertTrue(is_safe_integer(2**53 - 1))
        for bad in [True, False, 1.0, "1", None, 2**53, -(2**53)]:
            self.assertFalse(is_safe_integer(bad))


if __name__ == "__main__":
    unittest.main()
