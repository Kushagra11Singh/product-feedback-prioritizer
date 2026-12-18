import pandas as pd
import pytest

from feedback_prioritizer.loader import FeedbackError, load_feedback


def write_csv(tmp_path, rows, columns=None):
    columns = columns or ["id", "date", "source", "user_type", "text", "severity"]
    path = tmp_path / "feedback.csv"
    pd.DataFrame(rows, columns=columns).to_csv(path, index=False)
    return path


def test_missing_column_raises(tmp_path):
    path = write_csv(tmp_path, [[1, "2026-01-01", "survey", "admin", "slow"]],
                     columns=["id", "date", "source", "user_type", "text"])
    with pytest.raises(FeedbackError):
        load_feedback(path)


def test_invalid_rows_are_dropped_and_counted(tmp_path):
    rows = [
        [1, "2026-01-01", "survey", "admin", "App is slow", 3],
        [2, "2026-01-02", "survey", "admin", "", 3],              # empty text
        [3, "2026-01-03", "survey", "admin", "Bad severity", 9],  # severity out of range
        [4, "not a date", "survey", "admin", "Bad date", 2],      # bad date
        [1, "2026-01-05", "survey", "admin", "Duplicate id", 2],  # duplicate id
    ]
    result = load_feedback(write_csv(tmp_path, rows))
    assert result.rows_read == 5
    assert result.rows_dropped == 4
    assert list(result.data["id"]) == [1]
    assert result.data["severity"].dtype == "int64"
