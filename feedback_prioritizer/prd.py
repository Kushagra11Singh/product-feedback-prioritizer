"""Step 4: draft a one-page requirements document (PRD) for a theme.

The draft is filled with real evidence from the data (counts, user types,
real quotes). The parts that need human judgement (goals, final acceptance
criteria) are clearly marked so a product owner finishes them.
"""

import re
from pathlib import Path
from string import Template

import pandas as pd


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def render_prd(theme_row: pd.Series, df: pd.DataFrame, template_path) -> str:
    theme = theme_row["theme"]
    subset = df[df["theme"] == theme]

    user_counts = subset["user_type"].value_counts()
    main_user = user_counts.index[0]
    users_text = ", ".join(f"{u} ({n})" for u, n in user_counts.items())

    # Show the three most severe (then most recent) comments as real evidence.
    top_quotes = subset.sort_values(["severity", "date"], ascending=[False, False]).head(3)
    quotes_text = "\n".join(
        f'- "{row.text}" ({row.user_type}, {row.source}, severity {row.severity})'
        for row in top_quotes.itertuples()
    )

    template = Template(Path(template_path).read_text(encoding="utf-8"))
    return template.safe_substitute(
        theme=theme,
        reach=int(theme_row["reach"]),
        impact=theme_row["impact"],
        sources=int(theme_row["sources"]),
        confidence=theme_row["confidence"],
        effort=theme_row["effort"],
        rice=theme_row["rice"],
        rank=int(theme_row["rank"]),
        users=users_text,
        main_user=main_user,
        quotes=quotes_text,
    )
