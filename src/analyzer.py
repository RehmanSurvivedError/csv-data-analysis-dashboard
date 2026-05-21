import pandas as pd


def validate_dataframe(df: pd.DataFrame) -> None:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")


def validate_column(df: pd.DataFrame, column: str) -> None:
    if column not in df.columns:
        raise ValueError(f"Column '{column}' does not exist.")


def validate_numeric_column(df: pd.DataFrame, column: str) -> None:
    if not pd.api.types.is_numeric_dtype(df[column]):
        raise TypeError(f"Column '{column}' must contain numeric data.")


def statistics_report(df: pd.DataFrame) -> pd.DataFrame:
    validate_dataframe(df)

    return df.describe()


def get_mean(df: pd.DataFrame, column: str) -> float:
    validate_dataframe(df)
    validate_column(df, column)
    validate_numeric_column(df, column)

    return float(df[column].mean())


def get_median(df: pd.DataFrame, column: str) -> float:
    validate_dataframe(df)
    validate_column(df, column)
    validate_numeric_column(df, column)

    return float(df[column].median())


def get_min(df: pd.DataFrame, column: str) -> float:
    validate_dataframe(df)
    validate_column(df, column)
    validate_numeric_column(df, column)

    return float(df[column].min())


def get_max(df: pd.DataFrame, column: str) -> float:
    validate_dataframe(df)
    validate_column(df, column)
    validate_numeric_column(df, column)

    return float(df[column].max())


def get_mode(df: pd.DataFrame, column: str) -> object:
    validate_dataframe(df)
    validate_column(df, column)

    mode_values = df[column].mode()

    if mode_values.empty:
        return None

    return mode_values[0]


def get_correlation(df: pd.DataFrame, method: str = "pearson", numeric_only: bool = True) -> pd.DataFrame:
    validate_dataframe(df)

    valid_methods = ["pearson", "kendall", "spearman"]

    if method not in valid_methods:
        raise ValueError(
            f"Invalid method '{method}'. "
            f"Choose from {valid_methods}"
        )

    return df.corr(method=method, numeric_only=numeric_only)  # type: ignore