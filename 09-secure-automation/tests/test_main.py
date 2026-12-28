import tempfile
import unittest

from pathlib import Path
from unittest.mock import patch

import config
import main


class SecureSalesAutomationTests(unittest.TestCase):
    def test_sample_sales_report_is_correct(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            output_dir = Path(temporary_directory)

            result = main.process_sales(main.INPUT_DIR, output_dir)
            report_file = output_dir / "sales_report.csv"

            self.assertEqual(result["status"], "SUCCESS")
            self.assertEqual(result["records_processed"], 4)
            self.assertEqual(result["total_revenue"], 14150)
            self.assertTrue(report_file.is_file())

            report_content = report_file.read_text(encoding="utf-8")
            self.assertIn("Records Processed,4", report_content)
            self.assertIn("Total Revenue (GHS),14150.00", report_content)

    def test_invalid_rows_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            input_dir = Path(temporary_directory) / "input"
            output_dir = Path(temporary_directory) / "output"
            input_dir.mkdir()

            csv_file = input_dir / "sales.csv"
            csv_file.write_text(
                "Date,Product,Quantity,UnitPrice\n"
                "2026-12-18,Laptop,2,4500\n"
                "2026-12-19,Monitor,-1,1200\n"
                "2026-12-19,Keyboard,five,150\n",
                encoding="utf-8",
            )

            result = main.process_sales(input_dir, output_dir)

            self.assertEqual(result["records_processed"], 1)
            self.assertEqual(result["total_revenue"], 9000)

    def test_missing_file_is_reported(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)

            with self.assertRaises(FileNotFoundError):
                main.process_sales(root / "missing-input", root / "output")

    def test_missing_required_columns_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            input_dir = root / "input"
            output_dir = root / "output"
            input_dir.mkdir()

            (input_dir / "sales.csv").write_text(
                "Date,Product,Quantity\n"
                "2026-12-18,Laptop,2\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "Missing columns"):
                main.process_sales(input_dir, output_dir)

    def test_safe_path_rejects_path_traversal(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            approved = Path(temporary_directory) / "reports"
            approved.mkdir()

            with self.assertRaisesRegex(ValueError, "approved directory"):
                main.safe_path(approved, "../secret.txt")

    def test_api_token_is_not_logged_as_a_secret(self):
        with patch.object(config, "API_TOKEN", "test-secret"):
            self.assertTrue(config.api_token_is_configured())

        with patch.object(config, "API_TOKEN", None):
            self.assertFalse(config.api_token_is_configured())


if __name__ == "__main__":
    unittest.main()
