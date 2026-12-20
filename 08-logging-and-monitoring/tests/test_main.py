import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

import main


class SalesAutomationTests(unittest.TestCase):
    def test_sample_sales_summary_is_correct(self):
        result = main.process_sales(main.INPUT_FILE)

        self.assertEqual(result["status"], "SUCCESS")
        self.assertEqual(result["records_processed"], 4)
        self.assertEqual(result["records_rejected"], 0)
        self.assertEqual(result["total_revenue"], 14150)

    def test_missing_file_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            missing_file = Path(temporary_directory) / "missing.csv"
            with self.assertRaises(FileNotFoundError):
                main.process_sales(missing_file)

    def test_missing_required_columns_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_file = Path(temporary_directory) / "sales.csv"
            csv_file.write_text(
                "Date,Product,Quantity\n"
                "2026-12-18,Laptop,2\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Missing columns"):
                main.process_sales(csv_file)

    def test_invalid_rows_are_rejected_and_valid_rows_processed(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_file = Path(temporary_directory) / "sales.csv"
            csv_file.write_text(
                "Date,Product,Quantity,UnitPrice\n"
                "2026-12-18,Laptop,2,4500\n"
                "2026-12-19,Monitor,-1,1200\n"
                "2026-12-19,Keyboard,five,150\n",
                encoding="utf-8",
            )

            result = main.process_sales(csv_file)

            self.assertEqual(result["records_processed"], 1)
            self.assertEqual(result["records_rejected"], 2)
            self.assertEqual(result["total_revenue"], 9000)


if __name__ == "__main__":
    unittest.main()
