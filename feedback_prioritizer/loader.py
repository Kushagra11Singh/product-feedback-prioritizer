"""Step 1: load the feedback CSV and clean it.

Real feedback is messy. Instead of crashing on a bad row, we drop it and
report how many rows were dropped so nothing disappears silently.
"""

from dataclasses import dataclass

import pandas as pd

REQUIRED_COLUMNS = ["id", "date", "source", "user_type", "text", "severity"]


class FeedbackError(ValueError):
    """Raised when the input file cannot be used at all."""


@dataclass
class LoadResult:
    data: pd.DataFrame
    rows_read: int
    rows_dropped: int


def load_feedback(path) -> LoadResult:
    df = pd.read_csv(path)

    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise FeedbackError(f"Input file is missing columns: {', '.join(missing)}")

    rows_read = len(df)

    df["text"] = df["text"].astype("string").str.strip()
    df["severity"] = pd.to_numeric(df["severity"], errors="coerce")
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # A row is valid only if it has text, a severity from 1 to 4 and a real date.
    has_text = (df["text"].notna() & (df["text"] != "")).fillna(False)
    valid_severity = df["severity"].between(1, 4)  # 1 = minor ... 4 = critical
    valid_date = df["date"].notna()

    clean = df[has_text & valid_severity & valid_date].copy()
    # If the same id appears twice, keep the first one.
    clean = clean.drop_duplicates(subset="id", keep="first")
    clean["severity"] = clean["severity"].astype(int)
    clean = clean.reset_index(drop=True)

    return LoadResult(data=clean, rows_read=rows_read, rows_dropped=rows_read - len(clean))
