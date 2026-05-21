import pandas as pd
from typing import Optional, Any


def check_missing_values(df: pd.DataFrame) -> pd.Series:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")

    return df.isnull().sum()


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")

    return df.drop_duplicates()


def fill_missing_values(df: pd.DataFrame, column: str, value: Any) -> pd.DataFrame:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")

    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")

    df.loc[:, column] = df[column].fillna(value)

    return df


def drop_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """
    Removes rows containing missing values.
    """

    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")

    return df.dropna()


def save_cleaned_data(df: pd.DataFrame, file_path: str) -> None:
    """
    Saves cleaned DataFrame to a CSV file.
    """

    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")

    try:
        df.to_csv(file_path, index=False)
        print(f"Cleaned data saved successfully to: {file_path}")

    except Exception as e:
        raise IOError(f"Could not save file: {e}")