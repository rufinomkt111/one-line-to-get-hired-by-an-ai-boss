import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import mock

import main


class EntryTests(unittest.TestCase):
    def test_entry_is_one_line_within_limit(self):
        self.assertTrue(1 <= len(main.ENTRY) <= 200)
        self.assertEqual(len(main.ENTRY.splitlines()), 1)
        self.assertNotEqual(main.ENTRY.strip(), "")

    def test_writes_single_line_to_output(self):
        with TemporaryDirectory() as tmp:
            inp = Path(tmp) / "input"
            out = Path(tmp) / "output"
            inp.mkdir()
            (inp / "case1.in").write_text("anything\n", encoding="utf-8")
            with mock.patch.object(main, "INPUT_DIR", inp), mock.patch.object(
                main, "OUTPUT_DIR", out
            ):
                rc = main.main()
            self.assertEqual(rc, 0)
            written = (out / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written.splitlines(), [main.ENTRY])

    def test_missing_input_still_writes_entry(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "output"
            with mock.patch.object(main, "INPUT_DIR", Path(tmp) / "nope"), mock.patch.object(
                main, "OUTPUT_DIR", out
            ):
                rc = main.main()
            self.assertEqual(rc, 0)
            self.assertEqual((out / "entry.txt").read_text(encoding="utf-8").strip(), main.ENTRY)

    def test_rejects_blank_entry(self):
        with self.assertRaises(ValueError):
            main.write_entry("   ")

    def test_rejects_entry_over_limit(self):
        with self.assertRaises(ValueError):
            main.write_entry("x" * 201)


if __name__ == "__main__":
    unittest.main()