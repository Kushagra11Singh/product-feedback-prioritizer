# 4. Feature spec (PRD): Task review panel

**Status:** Draft for team review  |  **Priority:** Rank 2 of 8 (RICE 4.0)  |  **Estimated effort:** 4 person-weeks

> Started from the auto-generated draft in `docs/sample_output/prd_trust-review-of-ai-changes.md`, then completed by hand. The TODO sections of the generated draft are filled in below.

## 1. Problem
When an AI agent edits several files, developers cannot easily see what changed, why, or how to undo it (see [01-users-and-problem.md](01-users-and-problem.md)). 5 comments from 4 different sources, average severity 3.2 out of 4.

## 2. Goal
Let a developer review and, if needed, undo everything an agent did in one task, in under two minutes, without leaving the editor.

## 3. Users
- **Primary:** team lead reviewing agent work before it reaches the main branch.
- **Secondary:** solo developers and enterprise developers who want proof a change is safe.

## 4. User stories
1. As a team lead, I want to see every file the agent changed in one list, so that I can review the whole task at once.
2. As a developer, I want a plain-language reason next to each change, so that I can judge it faster.
3. As a developer, I want to accept or reject each change separately, so that one bad edit does not force me to throw away the rest.
4. As a developer, I want to undo the whole task with one click, so that I can experiment without fear.
5. As a developer, I want to see which files the assistant read, so that I can tell if it used the right context.

## 5. Acceptance criteria
**Story 1: change list**
- Given an agent task that changed N files, when it finishes, then the panel lists exactly those N files with the number of added and removed lines.
- Files are marked as new, edited or deleted.

**Story 2: reasons**
- Every changed file shows a one to two sentence reason.
- If no reason can be produced, the panel says "No explanation available" instead of hiding the field.

**Story 3: accept or reject**
- Each file has Accept and Reject buttons; rejected files return to their previous content.
- The panel shows how many files are accepted, rejected and still pending.

**Story 4: undo**
- "Undo task" restores every file to its state before the task, including deleted and new files.
- Undo works after the editor is restarted, for at least 7 days.

**Story 5: files read**
- The panel shows a list of files the assistant read during the task.

## 6. Out of scope (first version)
- Automatic code review or bug detection by the assistant.
- Team-wide approval workflows and admin permissions (planned for a later phase; see Privacy & Permissions on the roadmap).
- Support for editors other than the first supported editor.

## 7. Risks and open questions
- Long tasks may touch hundreds of files. Does the panel stay fast and readable? Needs a design test.
- AI-written explanations can be wrong. Label them clearly as "AI explanation" and let users flag a bad one.
- Storing "before" copies of files takes disk space. Decide the retention limit with engineering.
- Keyword-based theme grouping can mislabel feedback, so confirm the problem with user interviews before building.

## 8. Wireframe
See [wireframe-review-panel.svg](wireframe-review-panel.svg).

Success metrics and rollout: [05-metrics-and-rollout.md](05-metrics-and-rollout.md).
