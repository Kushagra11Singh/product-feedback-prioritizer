"""Command-line entry point: ties steps 1-5 together."""

import argparse
import sys
from pathlib import Path

from feedback_prioritizer.loader import FeedbackError, load_feedback
from feedback_prioritizer.prd import render_prd, slugify
from feedback_prioritizer.report import write_backlog_csv, write_report
from feedback_prioritizer.scoring import load_effort, score_themes
from feedback_prioritizer.themes import assign_themes, load_theme_map

ROOT = Path(__file__).resolve().parent.parent


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="feedback_prioritizer",
        description="Turn raw user feedback into a ranked backlog and a draft PRD.",
    )
    p.add_argument("--input", default=ROOT / "data" / "sample_feedback.csv", help="feedback CSV")
    p.add_argument("--themes", default=ROOT / "config" / "themes.json", help="theme keywords")
    p.add_argument("--effort", default=ROOT / "config" / "effort.json", help="effort estimates")
    p.add_argument("--template", default=ROOT / "templates" / "prd_template.md", help="PRD template")
    p.add_argument("--out-dir", default=ROOT / "output", help="where results are written")
    p.add_argument("--top", type=int, default=5, help="themes to show in the report")
    p.add_argument("--prd-count", type=int, default=1, help="draft PRDs to generate")
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    try:
        loaded = load_feedback(args.input)
    except (FeedbackError, FileNotFoundError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    themed = assign_themes(loaded.data, load_theme_map(args.themes))
    scored = score_themes(themed, load_effort(args.effort))

    if scored.empty:
        print("No themed feedback found. Check config/themes.json.", file=sys.stderr)
        return 1

    write_backlog_csv(scored, out_dir)
    write_report(scored, themed, loaded.rows_read, loaded.rows_dropped, args.top, out_dir)

    for _, row in scored.head(args.prd_count).iterrows():
        prd_text = render_prd(row, themed, args.template)
        (out_dir / f"prd_{slugify(row['theme'])}.md").write_text(prd_text, encoding="utf-8")

    print(f"Read {loaded.rows_read} rows, dropped {loaded.rows_dropped}.")
    print(f"Top theme: {scored.iloc[0]['theme']} (RICE {scored.iloc[0]['rice']})")
    print(f"Results written to {out_dir}")
    return 0
