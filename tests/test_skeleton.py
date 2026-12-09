"""Checks that the empty Python project is wired up; it tests no Concord behaviour."""

import sqlite3
import unittest

import concord


class SkeletonTest(unittest.TestCase):
    def test_package_imports(self):
        self.assertEqual(concord.__version__, "0.1.0")

    def test_sqlite_is_available(self):
        connection = sqlite3.connect(":memory:")
        try:
            self.assertEqual(connection.execute("select 1").fetchone(), (1,))
        finally:
            connection.close()


if __name__ == "__main__":
    unittest.main()
