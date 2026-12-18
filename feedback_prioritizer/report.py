"""Step 5: write the outputs (CSV backlog + readable Markdown report)."""

from pathlib import Path

import pandas as pd

# Roadmap buckets by rank: the first 2 themes are "Now", the next 2 "Next",
# everything else "Later". Change these numbers to fit your team's capacity.
NOW_COUNT = 2
NEXT_COUNT = 2


def markdown_table(df: pd.DataFrame) -> str:
    """Render a DataFrame as a Markdown table (no extra library needed)."""
    header = "| " + " | ".join(df.columns) + " |"
    divider = "| " + " | ".join("---" for _ in df.columns) + " |"
    rows = ["| " + " | ".join(str(v) for v in row) + " |" for row in df.itertuples(index=False)]
    return "\n".join([header, divider, *rows])


def roadmap_lines(scored: pd.DataFrame) -> list:
    """Turn the ranked themes into a simple Now / Next / Later roadmap."""
    themes = list(scored["theme"])
    now = themes[:NOW_COUNT]
    nxt = themes[NOW_COUNT:NOW_COUNT + NEXT_COUNT]
    later = themes[NOW_COUNT + NEXT_COUNT:]

    lines = ["## Roadmap view (Now / Next / Later)", ""]
    for label, items in (("Now", now), ("Next", nxt), ("Later", later)):
        lines.append(f"- **{label}:** " + (", ".join(items) if items else "nothing yet"))
    lines.append("")
    return lines


def write_backlog_csv(scored: pd.DataFrame, out_dir: Path) -> Path:
    path = out_dir / "backlog.csv"
    scored.to_csv(path, index=False)
    return path


def write_report(
    scored: pd.DataFrame,
    themed: pd.DataFrame,
    rows_read: int,
    rows_dropped: int,
    top: int,
    out_dir: Path,
) -> Path:
    unthemed = int((themed["theme"] == "Other").sum())
    date_from = themed["date"].min().date()
    date_to = themed["date"].max().date()

    lines = [
        "# Feedback Prioritisation Report",
        "",
        f"- Feedback period: {date_from} to {date_to}",
        f"- Rows read: {rows_read} (dropped as invalid: {rows_dropped})",
        f"- Comments without a theme ('Other'): {unthemed}",
        "",
        f"## Top {top} themes by RICE score",
        "",
        markdown_table(scored.head(top)),
        "",
        *roadmap_lines(scored),
        "## How to read this",
        "",
        "- **reach**: number of comments about the theme",
        "- **impact**: average severity (1 = minor, 4 = critical)",
        "- **confidence**: higher when several independent sources report the same thing",
        "- **effort**: team estimate in person-weeks (config/effort.json)",
        "- **rice**: reach x impact x confidence / effort. Higher means do it sooner",
        "",
        "RICE ranks the *order to consider* items. It does not replace judgement:"
        " review the themes with the team before committing.",
        "",
    ]
    path = out_dir / "report.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path
