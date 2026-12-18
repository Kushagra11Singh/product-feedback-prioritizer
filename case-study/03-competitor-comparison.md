# 3. Competitor comparison

> Based on public descriptions and the author's own use of these tools. Products change quickly, so re-check each row before quoting it. The comparison is deliberately limited to the problem in this case study: reviewing and controlling what an AI agent changes.

| | Cursor | GitHub Copilot | Claude Code |
| --- | --- | --- | --- |
| **Where it lives** | An AI-first code editor | Inside popular editors (VS Code, JetBrains) and on GitHub | In the terminal, with editor integrations |
| **How it works on code** | Chat and agent inside the editor, with project-wide context | Completions, chat and agent modes in the editor | Agent that reads files and runs commands in your project |
| **How changes are shown** | Proposed edits appear as diffs in the editor | Proposed edits appear in the editor; also works through pull requests | Shows planned edits and asks for permission before acting |
| **Control and permissions** | Accept or reject proposed edits | Accept or reject suggestions; organisation-level policies | Permission prompts before actions; project instructions file |
| **Where it is strongest** | Smooth editor experience | Reach, GitHub integration, enterprise adoption | Autonomous multi-step work on a whole project |

Gap each tool leaves open for this problem:

- **Cursor:** strong inline review, but the developer decides edit by edit. It is not clear that there is a single "everything the agent did in this task" summary (worth verifying).
- **GitHub Copilot:** the pull request is a natural review point, but it comes late (after the work is done).
- **Claude Code:** permission prompts build trust step by step, but reviewing a large multi-file result in a terminal can be hard.

## Takeaway

All three show that developers value *seeing and approving* what an AI does. The opening for a new product is a **task-level review panel**: one place to see every file the agent read and changed, an explanation for each change, and one-click undo for the whole task. It combines editor-style diffs with the careful permission model of agent tools.

## What I would verify next

- Try the same multi-file task in each tool and time how long review takes.
- Ask five developers how they review agent output today.
