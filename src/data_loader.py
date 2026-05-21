import pandas as pd
from typing import List, Tuple


def load_csv(file_path: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(file_path)

        if df.empty:
            raise ValueError("CSV file is empty.")

        return df

    except FileNotFoundError:
        raise FileNotFoundError(f"File not found: {file_path}")

    except pd.errors.EmptyDataError:
        raise ValueError("CSV file contains no data.")

    except Exception as e:
        raise Exception(f"Error loading CSV file: {e}")


def preview_df(df: pd.DataFrame, n: int = 5) -> None:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    if df.empty:
        raise ValueError("DataFrame is empty.")

    print(df.head(n))


def get_shape(df: pd.DataFrame) -> Tuple[int, int]:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    return df.shape


def get_columns(df: pd.DataFrame) -> List[str]:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    return df.columns.tolist()


def get_dtypes(df: pd.DataFrame) -> pd.Series:
    if df is None:
        raise ValueError("DataFrame cannot be None.")

    return df.dtypes