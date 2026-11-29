import tempfile
import unittest
from pathlib import Path

import pandas as pd

import main


class SalesDataTests(unittest.TestCase):
    def test_sample_data_summary_is_correct(self):
        records = main.load_data(main.INPUT_FILE)
        clean, rejected = main.clean_data(records)
        analysed, summary, product, regional, monthly = main.analyse_data(clean)

        self.assertEqual(len(clean), 10)
        self.assertTrue(rejected.empty)
        self.assertEqual(analysed["Revenue"].sum(), 49700)
        self.assertEqual(summary.loc[0, "Value"], 49700)

    def test_load_data_rejects_missing_columns(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_file = Path(temporary_directory) / "sales.csv"
            csv_file.write_text(
                "Date,Product,Quantity\n"
                "2026-11-01,Laptop,1\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "Missing columns"):
                main.load_data(csv_file)

    def test_clean_data_rejects_invalid_rows(self):
        data = pd.DataFrame(
            {
                "Date": ["2026-11-01", "invalid"],
                "Product": ["Laptop", "Monitor"],
                "Quantity": [1, -2],
                "UnitPrice": [4500, 1200],
                "Region": ["Accra", "Kumasi"],
            }
        )
        clean, rejected = main.clean_data(data)
        self.assertEqual(len(clean), 1)
        self.assertEqual(len(rejected), 1)


if __name__ == "__main__":
    unittest.main()
