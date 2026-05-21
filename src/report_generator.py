import pandas as pd
from typing import List


def validate_dataframe(df: pd.DataFrame) -> None:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")


def generate_summary_report(df: pd.DataFrame) -> str:
    validate_dataframe(df)

    report = []
    report.append("CSV DATA ANALYSIS REPORT")
    report.append("=" * 40)

    rows, cols = df.shape
    report.append(f"Dataset Shape: {rows} rows x {cols} columns")
    report.append("")

    report.append("STATISTICAL SUMMARY")
    report.append("-" * 40)

    stats = df.describe()

    report.append(stats.to_string())
    report.append("")

    return "\n".join(report)


def generate_insights(df: pd.DataFrame) -> List[str]:

    validate_dataframe(df)

    insights = []

    numeric_columns = df.select_dtypes(include="number").columns

    if len(numeric_columns) == 0:
        insights.append("No numerical columns found for analysis.")
        return insights

    for column in numeric_columns:

        mean_value = df[column].mean()
        max_value = df[column].max()
        min_value = df[column].min()

        insights.append(
            f"Column '{column}' has an average value of {mean_value:.2f}"
        )

        insights.append(
            f"Highest value in '{column}' is {max_value}"
        )

        insights.append(
            f"Lowest value in '{column}' is {min_value}"
        )

    return insights


def export_report(report: str, file_path: str) -> None:
    if not report.strip():
        raise ValueError("Report content is empty.")

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(report)

        print(f"Report exported successfully to: {file_path}")

    except Exception as e:
        raise IOError(f"Could not export report: {e}")