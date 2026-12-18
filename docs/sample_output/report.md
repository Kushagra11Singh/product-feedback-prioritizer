# Feedback Prioritisation Report

- Feedback period: 2026-09-02 to 2026-10-28
- Rows read: 42 (dropped as invalid: 2)
- Comments without a theme ('Other'): 2

## Top 5 themes by RICE score

| rank | theme | reach | impact | confidence | effort | rice | sources |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Setup & Onboarding | 5 | 2.4 | 1.0 | 2.0 | 6.0 | 4 |
| 2 | Trust & Review of AI Changes | 5 | 3.2 | 1.0 | 4.0 | 4.0 | 4 |
| 3 | Privacy & Permissions | 4 | 3.5 | 1.0 | 4.0 | 3.5 | 3 |
| 4 | Speed & Indexing | 6 | 2.5 | 1.0 | 5.0 | 3.0 | 4 |
| 5 | Suggestion Accuracy | 5 | 3.2 | 1.0 | 6.0 | 2.67 | 4 |

## Roadmap view (Now / Next / Later)

- **Now:** Setup & Onboarding, Trust & Review of AI Changes
- **Next:** Privacy & Permissions, Speed & Indexing
- **Later:** Suggestion Accuracy, Cost & Limits, Codebase Understanding, IDE & Tool Integration

## How to read this

- **reach**: number of comments about the theme
- **impact**: average severity (1 = minor, 4 = critical)
- **confidence**: higher when several independent sources report the same thing
- **effort**: team estimate in person-weeks (config/effort.json)
- **rice**: reach x impact x confidence / effort. Higher means do it sooner

RICE ranks the *order to consider* items. It does not replace judgement: review the themes with the team before committing.
