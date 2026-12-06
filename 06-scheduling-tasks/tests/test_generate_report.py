import tempfile
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from openpyxl import load_workbook

import generate_report


class GenerateReportTests(unittest.TestCase):
    def test_sample_report_total_is_correct(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            report_dir = Path(temporary_directory) / "reports"
            output = StringIO()
            with (
                patch.object(generate_report, "REPORT_DIR", report_dir),
                redirect_stdout(output),
            ):
                report_path = generate_report.generate_report()

            self.assertTrue(report_path.is_file())
            self.assertIn("Total revenue: GHS 16,500.00", output.getvalue())

            workbook = load_workbook(report_path, data_only=True)
            self.assertEqual(workbook["Summary"]["B2"].value, 16500)
            self.assertEqual(workbook["Summary"]["B3"].value, 4)

    def test_missing_required_column_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_path = Path(temporary_directory) / "sales.csv"
            csv_path.write_text(
                "Date,Product,Quantity\n"
                "2026-12-01,Laptop,2\n",
                encoding="utf-8",
            )
            with patch.object(generate_report, "INPUT_FILE", csv_path):
                with self.assertRaisesRegex(ValueError, "Missing required"):
                    generate_report.generate_report()


if __name__ == "__main__":
    unittest.main()
