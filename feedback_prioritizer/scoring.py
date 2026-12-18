"""Step 3: score every theme with RICE and rank them.

RICE = (Reach x Impact x Confidence) / Effort

    Reach       how many pieces of feedback mention the theme
    Impact      average severity of those comments (1 minor ... 4 critical)
    Confidence  more independent sources (app store, tickets, surveys...)
                means we trust the signal more: sources / 3, capped at 1.0
                and never below 0.34
    Effort      estimated person-weeks, supplied by the team in
                config/effort.json (unknown themes default to 3)
"""

import json

import pandas as pd

from feedback_prioritizer.themes import UNTHEMED

DEFAULT_EFFORT = 3.0
MIN_CONFIDENCE = 0.34


def load_effort(path) -> dict:
    if path is None:
        return {}
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


def score_themes(df: pd.DataFrame, effort: dict) -> pd.DataFrame:
    """Return one row per theme, ranked by RICE score (highest first)."""
    themed = df[df["theme"] != UNTHEMED]
    if themed.empty:
        return pd.DataFrame(
            columns=["rank", "theme", "reach", "impact", "confidence", "effort", "rice"]
        )

    # One row per theme: how many comments, average severity, how many distinct sources.
    summary = (
        themed.groupby("theme")
        .agg(
            reach=("id", "count"),
            impact=("severity", "mean"),
            sources=("source", "nunique"),
        )
        .reset_index()
    )

    summary["impact"] = summary["impact"].round(2)
    summary["confidence"] = (summary["sources"] / 3).clip(lower=MIN_CONFIDENCE, upper=1.0).round(2)
    summary["effort"] = summary["theme"].map(lambda t: float(effort.get(t, DEFAULT_EFFORT)))

    if (summary["effort"] <= 0).any():
        raise ValueError("Effort values must be greater than zero.")

    # The RICE formula itself.
    summary["rice"] = (
        summary["reach"] * summary["impact"] * summary["confidence"] / summary["effort"]
    ).round(2)

    summary = summary.sort_values(["rice", "reach"], ascending=False).reset_index(drop=True)
    summary.insert(0, "rank", summary.index + 1)
    return summary[["rank", "theme", "reach", "impact", "confidence", "effort", "rice", "sources"]]
