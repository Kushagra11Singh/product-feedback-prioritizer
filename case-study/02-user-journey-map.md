# 2. User journey map

**Persona:** Priya, a team lead who wants her team to use an AI coding agent on a real project.
**Goal:** Use the agent to make a change across several files without lowering code quality.

| Stage | What Priya does | What she thinks and feels | Pain point (from the data) | Opportunity |
| --- | --- | --- | --- | --- |
| 1. Discover | Reads about the assistant and tries the free plan | Curious, a little sceptical | Cost and limits unclear (#28, #30) | Show clear plan limits up front |
| 2. Set up | Installs the extension, configures it | Hopeful, then frustrated | Setup docs out of date (#18) | Guided setup checklist |
| 3. First task | Asks it to explain part of the project | Impressed if the answer is right | Loses context in large repos (#1, #33) | Show which files it used |
| 4. Agent edit | Lets the agent change several files | Nervous: "what did it touch?" | Cannot see all changes in one place (#9) | **Single review panel with a file-by-file diff** |
| 5. Verify | Reads the diff, runs the tests | Wants proof the change is safe | No explanation of why it changed things (#12) | **"Why this change?" note on every edit** |
| 6. Accept or undo | Accepts good changes, rejects bad ones | Anxious about mistakes | No simple multi-file undo (#10) | **One-click undo for the whole task** |
| 7. Roll out to team | Asks the team to adopt it | Worried about security | Permissions and data rules unclear (#26, #27) | Admin controls (later phase) |

**Moment that matters most:** stages 4 to 6. If Priya cannot review and undo safely, she stops at stage 4 and the team never adopts the tool. That is why the deep dive focuses on them.
