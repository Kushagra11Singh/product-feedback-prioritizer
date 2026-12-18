"""Step 2: group each comment into a theme using simple keyword matching.

Why keywords and not machine learning? They are easy to explain, easy to
audit (you can see exactly why a comment landed in a theme) and easy for a
non-technical teammate to edit in config/themes.json.
"""

import json

import pandas as pd

UNTHEMED = "Other"


def load_theme_map(path) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def assign_theme(text: str, theme_map: dict) -> str:
    """Return the theme with the most keyword hits.

    Ties go to the theme listed first in the config file. If nothing
    matches, the comment is labelled "Other".
    """
    lowered = text.lower()
    best_theme, best_hits = UNTHEMED, 0
    for theme, keywords in theme_map.items():
        hits = sum(lowered.count(k.lower()) for k in keywords)
        if hits > best_hits:
            best_theme, best_hits = theme, hits
    return best_theme


def assign_themes(df: pd.DataFrame, theme_map: dict) -> pd.DataFrame:
    out = df.copy()
    out["theme"] = out["text"].map(lambda t: assign_theme(str(t), theme_map))
    return out
