# Week 1 Mini-Lab: Expense Analysis

This project demonstrates Python, NumPy, Pandas, and Matplotlib on a fictional household expense log. All names, dates, and amounts are invented; amounts use USD solely for illustration.

## Files

- `expenses.csv`: original data (18 records), with intentional missing values, a repeated expense, whitespace, and a negative refund row.
- `expense_analysis.py`: reusable cleaning and analysis functions plus a command-line entry point.
- `clean.csv`: cleaned transactions created by the script.
- `category_totals.csv`: category totals and transaction counts.
- `category_totals.png`: labelled bar chart of category totals.
- `test_expense_analysis.py`: normal and boundary-case checks.
- `testing_evidence.txt`: captured test run and output summary.

## Run

Requires Python 3.10+ and `numpy`, `pandas`, and `matplotlib`.

```powershell
python -m pip install numpy pandas matplotlib
python expense_analysis.py
python -m unittest -v
```

The default run reads `expenses.csv` from the current directory and writes the three outputs beside it. To choose paths:

```powershell
python expense_analysis.py --input expenses.csv --output-dir output
```

The implementation uses NumPy for the underlying numerical stack and Pandas for parsing, validation, filtering, and aggregation; Matplotlib renders the chart.

## Cleaning rules

1. Require all five columns: `expense_id`, `date`, `category`, `description`, `amount`.
2. Trim text whitespace and treat empty text as missing; coerce invalid dates and amounts to missing.
3. Remove rows missing any required field.
4. Keep the first row for each `expense_id`.
5. Exclude zero and negative amounts (refund handling would need a separate business rule in real data).
6. Round amounts to cents and sort by date then ID.

## Observations

The cleaned sample has 13 transactions totaling $379.34. Category totals are: Food $130.70; Transport $52.00; Utilities $118.44; Entertainment $56.00; Health $22.20. Duplicate IDs, unusable missing fields, and a negative amount are removed under the stated rules. Food is the largest category, narrowly ahead of Utilities.

## Limitations

This is a small synthetic sample, so the findings are illustrative only. There is no currency conversion, tax treatment, budget comparison, merchant normalization, or refund reconciliation. Dropping incomplete rows can bias totals; a production workflow should preserve rejected rows in a review file. First-seen duplicate-ID retention assumes IDs uniquely identify transactions. The study sheet was not present in the supplied workspace, so its additional acceptance criteria could not be verified.

## Acceptance checklist

- [x] At least 12 fictional expense records with missing values and duplicates.
- [x] Original and cleaned CSV files.
- [x] Python cleaning and category analysis source.
- [x] Category totals and labelled chart.
- [x] README with instructions, observations, and limitations.
- [x] Normal and boundary-case testing evidence.
