# Product Feedback Prioritizer

A small Python tool that turns a pile of raw user feedback (support tickets, forum posts, survey answers, interview notes) into:

1. a **ranked list** of themes to fix or build first, scored with the RICE method,
2. a **Now / Next / Later roadmap view**, and
3. a **draft one-page requirements document (PRD)** for the top-ranked themes, filled with real evidence from the data.

The repository also contains a worked **[case study](case-study/README.md)** that uses the tool on feedback for a fictional AI coding assistant: user journey map, competitor comparison, finished PRD, wireframe and success metrics.

## Who is it for, and why?

Product managers, business analysts and small teams who receive feedback from many places and have to decide *what to work on first*. Doing this by hand means re-reading hundreds of comments and arguing from memory. This tool makes the reasoning visible: every ranking can be traced back to counts, severities and real quotes. It works for any product. Swap the CSV and the keyword lists and it works for invoicing software, a mobile app or an internal tool.

## How it works

```
feedback CSV -> clean & validate -> group into themes -> score with RICE -> report + roadmap + draft PRD
```

| Step | File | What it does |
| --- | --- | --- |
| 1 | `feedback_prioritizer/loader.py` | Reads the CSV, drops invalid rows (empty text, bad dates, severity outside 1-4, duplicate ids) and reports how many |
| 2 | `feedback_prioritizer/themes.py` | Assigns each comment to a theme using editable keyword lists |
| 3 | `feedback_prioritizer/scoring.py` | Scores each theme: RICE = Reach x Impact x Confidence / Effort |
| 4 | `feedback_prioritizer/prd.py` | Fills `templates/prd_template.md` with counts, user types and the highest-severity quotes |
| 5 | `feedback_prioritizer/report.py` | Writes `backlog.csv` and a readable `report.md` including the roadmap view |

### The RICE scoring used here

- **Reach**: number of comments about the theme
- **Impact**: average severity of those comments (1 = minor, 4 = critical)
- **Confidence**: sources / 3, capped at 1.0 (floor 0.34). The same problem reported in forums, support tickets *and* surveys is more trustworthy than one loud channel
- **Effort**: person-week estimate from `config/effort.json` (default 3)

## Quick start

Requires Python 3.9+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

python -m feedback_prioritizer --prd-count 2   # runs on the included sample data
python -m pytest                               # runs the tests
```

Results are written to `output/` (`backlog.csv`, `report.md`, `prd_<theme>.md`). Examples are in `docs/sample_output/`.

Use your own data:

```bash
python -m feedback_prioritizer --input my_feedback.csv --out-dir my_results --top 8 --prd-count 2
```

### Input format

| column | meaning |
| --- | --- |
| `id` | unique id |
| `date` | `YYYY-MM-DD` |
| `source` | where it came from (forum, support_ticket, survey, ...) |
| `user_type` | who said it (team_lead, student, ...) |
| `text` | the comment |
| `severity` | 1 (minor) to 4 (critical) |

The sample data (`data/sample_feedback.csv`) is **synthetic**, written for a fictional AI coding assistant. It includes two deliberately bad rows to show the validation.

## Sample result

| rank | theme | reach | impact | confidence | effort | rice |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Setup & Onboarding | 5 | 2.4 | 1.0 | 2.0 | 6.0 |
| 2 | Trust & Review of AI Changes | 5 | 3.2 | 1.0 | 4.0 | 4.0 |
| 3 | Privacy & Permissions | 4 | 3.5 | 1.0 | 4.0 | 3.5 |
| 4 | Speed & Indexing | 6 | 2.5 | 1.0 | 5.0 | 3.0 |
| 5 | Suggestion Accuracy | 5 | 3.2 | 1.0 | 6.0 | 2.67 |

Speed & Indexing has the most comments among these, but Setup & Onboarding ranks first because it is much cheaper to fix. That trade-off is exactly what RICE is meant to expose.

## Design decisions

- **Keyword themes instead of machine learning.** Easy to explain, easy to audit, and a non-technical teammate can edit `config/themes.json`.
- **Drop and count bad rows instead of crashing.** Real feedback is messy, but nothing disappears silently.
- **The PRD is a draft.** Goals, final acceptance criteria and out-of-scope items need human judgement, so they are marked `TODO` instead of being invented.

## Known limitations

- Keyword matching can mislabel a comment (for example sarcasm or comments about two topics). Spot-check a sample.
- Effort values are estimates entered by people, and the ranking is only as good as they are.
- Severity is taken from the input file; the tool does not judge it.
- The sample data is synthetic, so the case study shows the method, not real market findings.

## Ideas for next steps

- Sentiment scoring, and trend charts of themes over time
- Compare two time periods to see whether a fix reduced complaints
- Export the backlog straight to Jira or a spreadsheet

## Project layout

```
feedback_prioritizer/   the code (one file per step)
config/                 editable theme keywords and effort estimates
templates/              PRD template
data/                   sample feedback (synthetic)
case-study/             worked example: journey map, competitors, PRD, wireframe, metrics
tests/                  18 automated tests
docs/sample_output/     example results
.github/workflows/      runs the tests on every push
```

## License

MIT
