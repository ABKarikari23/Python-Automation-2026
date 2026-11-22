import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

import main


class SalesDataTests(unittest.TestCase):
    def test_sample_data_summary_is_correct(self) -> None:
        records = main.load_sales_data(main.CSV_FILE)
        summary = main.calculate_summary(records)

        self.assertEqual(summary["total_sales"], Decimal("20250"))
        self.assertEqual(summary["transactions"], 5)
        self.assertEqual(summary["average_sale"], Decimal("4050"))
        self.assertEqual(summary["highest_sale"]["total"], Decimal("9000"))

    def test_load_sales_data_rejects_missing_columns(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_file = Path(temporary_directory) / "sales.csv"
            csv_file.write_text(
                "Date,Product\n2026-11-16,Laptop\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(
                ValueError,
                "missing required columns",
            ):
                main.load_sales_data(csv_file)

    def test_load_sales_data_rejects_invalid_quantity(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_file = Path(temporary_directory) / "sales.csv"
            csv_file.write_text(
                "Date,Product,Quantity,UnitPrice\n"
                "2026-11-16,Laptop,0,4500\n",
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "CSV row 2"):
                main.load_sales_data(csv_file)


if __name__ == "__main__":
    unittest.main()
