"""Normal and boundary-case checks for the expense analysis."""
import unittest
import pandas as pd

from expense_analysis import clean_expenses, summarize


class ExpenseAnalysisTests(unittest.TestCase):
    def test_normal_data_trims_and_deduplicates(self):
        data = pd.DataFrame([
            ["A", "2026-01-01", " Food ", " Lunch ", 10],
            ["A", "2026-01-01", "Food", "Lunch", 10],
            ["B", "2026-01-02", "Transit", "Bus", 2.5],
        ], columns=["expense_id", "date", "category", "description", "amount"])
        clean = clean_expenses(data)
        self.assertEqual(len(clean), 2)
        self.assertEqual(clean.loc[0, "category"], "Food")
        self.assertEqual(summarize(clean)["total_amount"].sum(), 12.5)

    def test_missing_invalid_and_nonpositive_rows_are_removed(self):
        data = pd.DataFrame([
            ["A", "2026-01-01", "Food", "ok", 1],
            ["B", None, "Food", "missing date", 2],
            ["C", "not-a-date", "Food", "bad date", 2],
            ["D", "2026-01-01", "Food", "missing amount", None],
            ["E", "2026-01-01", "Food", "zero", 0],
            ["F", "2026-01-01", "Food", "negative", -1],
        ], columns=["expense_id", "date", "category", "description", "amount"])
        self.assertEqual(len(clean_expenses(data)), 1)

    def test_empty_input_returns_empty_summary(self):
        empty = pd.DataFrame(columns=["expense_id", "date", "category", "description", "amount"])
        clean = clean_expenses(empty)
        self.assertTrue(summarize(clean).empty)

    def test_missing_required_column_raises(self):
        with self.assertRaises(ValueError):
            clean_expenses(pd.DataFrame({"expense_id": []}))


if __name__ == "__main__":
    unittest.main(verbosity=2)
