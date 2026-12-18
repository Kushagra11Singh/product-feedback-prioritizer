# 5. Success metrics, MVP and rollout

## Success metrics

| Metric | Why it matters | How it is measured | Baseline | Target after 1 quarter |
| --- | --- | --- | --- | --- |
| Share of agent tasks reviewed in the panel | Shows people actually use it | Panel opened / agent tasks finished | 0% (new) | 60% |
| Task completion rate (accepted without undo) | Shows changes are good enough to keep | Tasks with at least one accepted file / all tasks | to be measured | +10 points |
| Undo usage | Shows the safety net is used, and which tasks go wrong | Undo clicks / tasks | 0 (new) | Track only; a very high rate signals poor agent quality |
| Time to review a task | Core goal of the feature | Panel open to last accept/reject | to be measured | under 2 minutes for tasks of up to 10 files |
| Comments about this theme | The original problem | Count in monthly feedback (this tool) | 5 | Fewer than 3 |
| Average severity of those comments | Are the remaining complaints less serious? | Average in this tool | 3.2 | Below 2.5 |

**Guardrail metric:** agent task completion time must not get worse by more than 5%, because a review step should not make the product feel slower.

## MVP scope (first release)
Includes: change list with line counts, per-file accept/reject, undo task, files-read list.
Leaves out: AI explanations (story 2) and admin controls, because explanations need extra quality testing and admin controls depend on the privacy work.

## Rollout plan
1. **Week 1-2:** Internal testing with five developers; fix blocking issues.
2. **Week 3:** Beta to 5% of users who opted in to previews; watch the guardrail metric.
3. **Week 4:** Interview 5 beta users about what was confusing.
4. **Week 6:** Release to everyone if the guardrail holds and review rate is above 40%; otherwise iterate.

## What would change my mind
- If beta users review less than 20% of tasks, the problem may be trust in the agent's quality, not the review tool. Focus would move to Suggestion Accuracy.
