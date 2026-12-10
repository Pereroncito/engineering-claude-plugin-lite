---
name: setup
description: Set up the flow in a project - find its parts and their real check commands, write .claude/flow/config.yml, and say which other plugins, tools and permissions each step would use, with the commands to add them. Also checks an existing setup.
argument-hint: "[check | builders | steps | models | plugins]"
disable-model-invocation: true
---

# Setup

Sets the flow up in this project, from what the project already has. It is safe on a big established codebase: it
reads, runs each check once, and writes only `.claude/flow/config.yml` (and, with the user's yes, a few lines of
`.claude/settings.json` and `.gitignore`). It installs nothing itself: it says what to install and how.

With an argument, do only that part: `check` (verify an existing setup, step 6), `builders` (1-2), `steps` (4),
`models` (5), `plugins` (3). The config's full format, with every default: [references/config.yml](references/config.yml).
An existing config: show what you would change as a diff, and change only what the user accepts.

## 1. The project's parts
Read [references/stacks.md](references/stacks.md) for the stacks you find. Look at the root and the build files:
- **The stack and the tools it already uses:** build tool and wrapper (`mvnw`, `gradlew`, `uv`, `poetry`), the
  linters, formatters and type checkers already configured, the test runner and how tests are laid out, CI files
  (`.github/workflows`, `Jenkinsfile`, `.gitlab-ci.yml`): CI shows the commands the team trusts.
- **The parts a change usually stays inside:** the modules (Maven `<modules>`, Gradle `include`, Python packages,
  workspaces). A big project has many modules but few parts: group modules that change together (a service and its
  libraries) and propose one builder per group, at most about 5. One app: one builder.
- **The rules that exist:** `CLAUDE.md` files, `CONTRIBUTING.md`, architecture docs, the linter configs. A part
  without a `CLAUDE.md`: say that `/init` writes one, and that the builders follow it.

Show the parts as a table (builder, paths, stack, rules) and ask once whether the grouping is right.

## 2. The checks, measured
For each builder, the commands that prove a change is sound, from the project's own scripts and CI: compile or type
check, lint or format check, the tests of its paths. Run each one once now (in the background when it may take
minutes), and record its result and duration:
- **Fails now on the untouched code:** it can't be a check yet (the flow would block every increment). Leave it
  out, say why, and offer it as a later fix.
- **Over about 3 minutes:** look for the scoped form (one module, the changed module and its dependents, a test
  marker) for `checks`, run while building and fixing, and put the full command under `final_checks`, which runs
  once per increment, at the evidence step before the gate.
- **Needs a service** (a database, a broker): say what it needs. A check that only works with it running goes under
  `final_checks` with a note, or stays out.

Show the checks with their durations before writing them.

## 3. Other plugins, tools and permissions
Read [references/plugins.md](references/plugins.md). Look at what this session already has: its skill list, its
agent types, and `claude plugin list` when the command works. Then report, as one table: each step, what it would
use, and whether the session has it. For what's missing, give the exact commands to add it, and say they take
effect in a new session. Never install anything yourself, and never change the user's global settings.
Then the tools the flow uses: `git` (needed), `gh` signed in (`gh auth status`; only for `/feature pr`).
Then permissions: the check commands run many times, so offer to allow them in the project's `.claude/settings.json`
(`permissions.allow`, e.g. `"Bash(./mvnw:*)"`), showing the exact lines. Write them only on a yes.

## 4. Steps
For each step, propose the skills (and for a sub-agent step, the agent) that fit from what step 3 found, following
the table in plugins.md. A step with nothing that fits keeps the flow's built-in way: say so, that is a fine default.

## 5. Models and effort
Ask once: one model for every sub-agent step (`defaults`), or per step. A common choice: the strongest model for
`plan`, `review` and `investigate`; a faster one for `research`; builders by the difficulty of their part. `inherit`
keeps the session's. Then ask, one question each:
- `flow.tier`: `balanced` (recommended: a high-risk increment also gets a security review), `economy` (one agent at
  a time, no extra review: for a tight plan), or `maximum` (a security and an architecture review on high risk, one
  more review round, and a full regression run before the close: for code where a miss is costly).
- `flow.gate`, the default each feature starts with: `every` increment stops for you (recommended for the first
  features), `risky` (only a high-risk or visual one), or `end` (you see them all at the close). A builder whose
  work you judge by looking (a UI) gets `visual: true`.
- `flow.tracking`: you commit, or builders commit locally.

## 6. Write, then check
Write the config with only what differs from the defaults. Ask whether `.claude/flow/` goes into `.gitignore`
(private notes) or is committed (the team shares specs and lessons). Then check the setup, which is also what
`/setup check` does on its own:
- every `agent` exists among the session's agent types (or as a copied `.claude/agents/<name>.md`);
- every skill is in the session's skill list;
- every builder's `paths` and `rules` exist;
- every `checks` command runs green now (the ones measured in step 2 needn't run again).

End with a short report: the builders and their checks, the steps and what they use, what to install (the commands),
what was left out and why, and how to start: `/feature <what to build>`, or `/investigate <a bug>`.
