import pandas as pd
import pytest

from feedback_prioritizer.scoring import score_themes


def make_df():
    return pd.DataFrame(
        {
            "id": [1, 2, 3, 4, 5],
            "source": ["survey", "app_store", "survey", "survey", "survey"],
            "severity": [4, 2, 1, 1, 1],
            "theme": ["Performance", "Performance", "Search", "Other", "Other"],
        }
    )


def test_rice_math_for_one_theme():
    scored = score_themes(make_df(), {"Performance": 2, "Search": 1})
    perf = scored[scored["theme"] == "Performance"].iloc[0]
    # reach 2, impact (4+2)/2 = 3, confidence 2 sources / 3 = 0.67, effort 2
    assert perf["reach"] == 2
    assert perf["impact"] == 3.0
    assert perf["confidence"] == 0.67
    assert perf["rice"] == pytest.approx(2 * 3.0 * 0.67 / 2, abs=0.01)


def test_ranked_highest_first_and_other_excluded():
    scored = score_themes(make_df(), {"Performance": 2, "Search": 1})
    assert list(scored["theme"]) == ["Performance", "Search"]
    assert list(scored["rank"]) == [1, 2]
    assert "Other" not in set(scored["theme"])


def test_missing_effort_uses_default():
    scored = score_themes(make_df(), {})
    assert set(scored["effort"]) == {3.0}


def test_zero_effort_is_rejected():
    with pytest.raises(ValueError):
        score_themes(make_df(), {"Performance": 0})


def test_confidence_has_a_floor():
    scored = score_themes(make_df(), {})
    search = scored[scored["theme"] == "Search"].iloc[0]
    assert search["confidence"] == 0.34  # 1 source -> 0.33, raised to the floor
