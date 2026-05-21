import os
import pandas as pd
import matplotlib.pyplot as plt


def validate_dataframe(df: pd.DataFrame) -> None:

    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")


def validate_column(df: pd.DataFrame, column: str) -> None:

    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")


def create_bar_chart(df: pd.DataFrame, column: str, output_path: str) -> None:

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    plt.figure()
    df[column].value_counts().plot(kind="bar")

    plt.title(f"Bar Chart - {column}")
    plt.tight_layout()

    plt.savefig(output_path)
    plt.close()

    print(f"Saved: {output_path}")


def create_line_chart(df: pd.DataFrame, column: str, output_path: str) -> None:

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    plt.figure()
    plt.plot(df[column])

    plt.title(f"Line Chart - {column}")
    plt.tight_layout()

    plt.savefig(output_path)
    plt.close()

    print(f"Saved: {output_path}")

def create_histogram(df: pd.DataFrame, column: str, output_path: str) -> None:

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    plt.figure()
    plt.hist(df[column], bins=10)

    plt.title(f"Histogram - {column}")
    plt.tight_layout()

    plt.savefig(output_path)
    plt.close()

    print(f"Saved: {output_path}")