"""Clean and summarize the fictional Week 1 expense dataset."""
from pathlib import Path
import argparse

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REQUIRED = ["expense_id", "date", "category", "description", "amount"]


def clean_expenses(data: pd.DataFrame) -> pd.DataFrame:
    """Normalize fields, discard duplicate IDs and unusable/nonpositive rows."""
    missing = set(REQUIRED) - set(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    result = data[REQUIRED].copy()
    for column in ("expense_id", "category", "description"):
        result[column] = result[column].astype("string").str.strip()
        result[column] = result[column].replace("", pd.NA)
    result["date"] = pd.to_datetime(result["date"], errors="coerce")
    result["amount"] = pd.to_numeric(result["amount"], errors="coerce")
    result = result.dropna(subset=REQUIRED)
    result = result.drop_duplicates(subset="expense_id", keep="first")
    result = result.loc[result["amount"] > 0].copy()
    result["amount"] = result["amount"].round(2)
    result = result.sort_values(["date", "expense_id"]).reset_index(drop=True)
    return result


def summarize(data: pd.DataFrame) -> pd.DataFrame:
    """Return alphabetically sorted category totals and record counts."""
    if data.empty:
        return pd.DataFrame({"category": pd.Series(dtype="string"),
                             "total_amount": pd.Series(dtype="float64"),
                             "transaction_count": pd.Series(dtype="int64")})
    totals = (data.groupby("category", as_index=False)
              .agg(total_amount=("amount", "sum"), transaction_count=("amount", "size")))
    totals["total_amount"] = totals["total_amount"].round(2)
    return totals.sort_values("category").reset_index(drop=True)


def save_chart(totals: pd.DataFrame, output: Path) -> None:
    fig, ax = plt.subplots(figsize=(9, 5.5))
    if totals.empty:
        ax.text(0.5, 0.5, "No valid expenses", ha="center", va="center", transform=ax.transAxes)
        ax.set_axis_off()
    else:
        bars = ax.bar(totals["category"], totals["total_amount"], color="#2b7a78")
        ax.bar_label(bars, fmt="$%.2f", padding=3)
        ax.set_ylabel("Total expense (USD)")
        ax.set_xlabel("Category")
        ax.tick_params(axis="x", rotation=25)
        ax.margins(y=0.15)
    ax.set_title("Expenses by Category")
    fig.tight_layout()
    fig.savefig(output, dpi=160)
    plt.close(fig)


def run(source: Path, output_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    raw = pd.read_csv(source)
    clean = clean_expenses(raw)
    totals = summarize(clean)
    output_dir.mkdir(parents=True, exist_ok=True)
    clean.to_csv(output_dir / "clean.csv", index=False, date_format="%Y-%m-%d")
    totals.to_csv(output_dir / "category_totals.csv", index=False)
    save_chart(totals, output_dir / "category_totals.png")
    return clean, totals


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=Path("expenses.csv"))
    parser.add_argument("--output-dir", type=Path, default=Path("."))
    args = parser.parse_args()
    clean, totals = run(args.input, args.output_dir)
    print(f"Cleaned records: {len(clean)}")
    print(totals.to_string(index=False))


if __name__ == "__main__":
    main()
