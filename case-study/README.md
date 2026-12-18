# Case study: prioritising feedback for an AI coding assistant

This folder shows the tool being used the way a product team would use it. The product is a **fictional AI coding assistant** (it plugs into an editor, answers questions about code and can edit several files as an "agent"). All feedback is synthetic, written to resemble what developers report about tools like this.

| # | File | What it shows |
| --- | --- | --- |
| 1 | [01-users-and-problem.md](01-users-and-problem.md) | Who the users are and what the data says |
| 2 | [02-user-journey-map.md](02-user-journey-map.md) | A developer's journey, with the pain points marked |
| 3 | [03-competitor-comparison.md](03-competitor-comparison.md) | How three well-known tools handle the same problem |
| 4 | [04-feature-spec-trust-and-review.md](04-feature-spec-trust-and-review.md) | A finished PRD with user stories, acceptance criteria and metrics |
| 5 | [wireframe-review-panel.svg](wireframe-review-panel.svg) | Low-fidelity wireframe of the proposed feature |
| 6 | [05-metrics-and-rollout.md](05-metrics-and-rollout.md) | Success metrics, MVP scope and a rollout plan |

## How the choice was made

Run `python -m feedback_prioritizer --prd-count 2` and the tool ranks eight themes (see `docs/sample_output/report.md`).

- **Rank 1, Setup & Onboarding**, is a cheap quick win: 2 person-weeks to fix.
- **Rank 2, Trust & Review of AI Changes**, is the one explored in depth. When an AI agent edits many files, the developer must be able to see, verify and undo what changed. This is the heart of whether developers will let an AI agent work on real projects, and it is among the most severe themes in the data (average severity 3.2 out of 4).

Both are on the "Now" lane of the roadmap. Choosing the second-ranked item for deeper work was a judgement call and is explained, not hidden: the ranking says what to consider first, and the team decides.
