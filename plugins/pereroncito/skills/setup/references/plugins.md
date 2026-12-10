# Other plugins for the steps

The flow runs fine with nothing else installed: every step has a built-in way. Other plugins make a step better at
its method. What follows is where to look; the session's own skill list (each skill's description) decides what is
actually there and what it does. Before configuring a skill, read its description: **a skill that runs a whole
workflow on its own** (it plans, then builds, then reviews, commits or merges) doesn't fit one step, because the flow
already runs that workflow, and the two would fight over the order.

## Skills or agents?
Give a step other plugins' know-how as **skills**, and keep the flow's own **agents** (`pereroncito:planner`,
`builder`, `reviewer`, `researcher`, `investigator`). Those agents know the flow's files: where the plan goes, how a
review round is written, which status comes next. Another plugin's agent doesn't, and the flow would stall. To change
how an agent works, copy the flow's agent into `.claude/agents/<name>.md`, edit it, and set `agent: <name>`.

## Where to look, per step
| Step | What fits | Examples to look for |
|---|---|---|
| `brainstorm` | exploring an idea before deciding | Superpowers' `brainstorming` |
| `interview` | questions with recommended answers until the decisions are made | Matt Pocock's `grilling` |
| `research` | reading docs or code to answer one question | a documentation-lookup skill for your stack's libraries |
| `plan` | how to write a plan a builder can follow | Superpowers' `writing-plans` (the planner keeps its plans short and leaves out the code that skill would write) |
| `build` | test-first work, the stack's idioms | Superpowers' `test-driven-development`, `verification-before-completion`; Matt Pocock's `tdd`; your stack's standards |
| `review` | what to look for in a change | a review checklist skill; your team's own standards |
| `investigate` | finding a root cause step by step | Superpowers' `systematic-debugging`; Matt Pocock's `diagnosing-bugs` |
| `retro` | turning a finished feature into lessons | Matt Pocock's `retro` |

Not for a step (they run their own workflow): Superpowers' `subagent-driven-development`, `executing-plans`,
`requesting-code-review` and `finishing-a-development-branch`; Matt Pocock's `implement`, `implement-spec`,
`to-spec` and `to-tickets`.

Not for a step either: a skill whose front matter says `disable-model-invocation: true`. Only you can start it
(`/grill-me`), so the flow can't load it; the session doesn't list it. Matt Pocock's `grill-me` and
`grill-with-docs` are such skills; `grilling` is the one a step can use.

## Installing them
Suggest only what the official plugin directory offers, with its install command, and never a marketplace the
user would have to add. A skill named above that the directory doesn't offer stays an example of what to look
for: name it, and leave finding it to the user.
- **Superpowers:** `/plugin install superpowers@claude-plugins-official`. Skills are named `superpowers:<skill>`.
- **Anything else:** `/plugin`, then Discover, and search for what the step needs (`tdd`, `debugging`, `interview`).
  The plugin's description says how its skills are named (`<plugin>:<skill>`).
- **Code intelligence for your language** (go to definition, find references, diagnostics): `/plugin`, then
  Discover, and search for the language (`java`, `python`, `kotlin`, ...). A language server plugin needs the
  language server itself installed on the machine; its description says which.
- **Skills the user already has** in `.claude/skills/` (their own, or copied by them from a plugin) work the same,
  and their names have no prefix (`grilling`, not `mattpocock-skills:grilling`).

A plugin installed now is there in the next session.

## Tools the flow uses
| Tool | For | Check |
|---|---|---|
| `git` | snapshots, diffs, commits | `git --version`; the project is a repository |
| `gh`, signed in | `/feature pr` only | `gh auth status` |
| A ticket tracker (Jira, Linear, GitHub Issues) | optional: the `ticket` of a feature | an MCP server or CLI for it, if the user wants tickets read or updated |
