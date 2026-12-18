import pandas as pd

from feedback_prioritizer.themes import assign_theme, assign_themes

THEMES = {
    "Performance": ["slow", "lag"],
    "Search": ["search", "find"],
}


def test_best_match_wins():
    assert assign_theme("Search is slow and lags", THEMES) == "Performance"


def test_matching_ignores_case():
    assert assign_theme("SEARCH is broken", THEMES) == "Search"


def test_tie_goes_to_first_theme_in_config():
    assert assign_theme("slow search", THEMES) == "Performance"


def test_no_match_is_other():
    assert assign_theme("Dark mode please", THEMES) == "Other"


def test_assign_themes_adds_column_without_changing_input():
    df = pd.DataFrame({"text": ["so slow", "dark mode"]})
    out = assign_themes(df, THEMES)
    assert list(out["theme"]) == ["Performance", "Other"]
    assert "theme" not in df.columns
