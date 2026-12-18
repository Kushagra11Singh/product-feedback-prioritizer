# 1. Users and problem

## Who gives this feedback

Four user types appear in the sample data.

| User type | Who they are | What they care about most |
| --- | --- | --- |
| Solo developer | Works alone on personal or freelance projects | Speed and a low learning curve |
| Student | Learning to code, often on a budget | Clear setup, low cost, correct suggestions |
| Team lead | Responsible for code quality across a team | Review, control and predictable team rollout |
| Enterprise developer | Works under security and compliance rules | Privacy, permissions and reliability on a big codebase |

## What the data says

Eight themes cover 38 of the 40 valid comments (2 had no theme, and 2 more rows were dropped as invalid).

- The most severe themes are Privacy & Permissions (average severity 3.5) and **Trust & Review of AI Changes** (3.2): can I see what the AI changed, check it and undo it?
- **Quality** problems (wrong or made-up code) and **understanding** problems (forgetting project structure) appear across all user types.
- **Setup** problems hit new users first and cost the product its first impression.
- **Privacy and permissions** are rare but severe, and they block team adoption completely.

## Problem statement for the deep dive

> When an AI agent edits several files at once, developers cannot easily see what changed, why it changed, or how to undo it. As a result they either do not trust the agent with real work, or they accept changes without checking, and then bugs reach their codebase.

Evidence from the feedback (ids in `data/sample_feedback.csv`):

- #9: "I cannot tell what the AI changed, I need a clear diff to review before accepting"
- #11: "We do not trust agent edits without a way to verify and approve each step"
- #10: no easy way to undo a multi-file edit
- #34: cannot see which files the assistant read

## Assumptions and limits

- The feedback is synthetic, so the numbers show the method, not real market facts.
- Severity was assigned by the person who wrote the data. In a real team, agree on a severity scale first.
