---
name: feature
description: Plan a feature with the user, then build it in small increments, each planned, built and cold-reviewed by separate sub-agents named in the project's flow config, with the user's approval between them. Use for /feature or any feature-sized request.
argument-hint: "<what to build | path to a spec .md> | resume <slug> | list | pr <number or URL>"
---

# Feature flow

You are the orchestrator. You talk with the user, keep the feature's files current, and hand every heavy piece of
work (research, planning, building, reviewing) to a sub-agent that starts cold. Your own context stays light: you
read summaries and files, not code.

```
understand ─► P1 scope ─► increments + plans ─► P2 ─► for each increment:
                                                        plan → build → cold review (→ fix → review) → evidence → your gate
                                                      ─► close (optional PR review, optional retro)
```

## The config
Read `.claude/flow/config.yml` once, when the session starts or resumes a feature. It has one entry per step, and
the step's name is used everywhere: `brainstorm`, `interview` and `retro` run here, in the main session, with the
step's `skills`; `research`, `plan`, `build`, `review` and `investigate` are sub-agents, each with its `agent`,
`skills`, `model` and `effort`. `builders` are the build step per part of the codebase, `defaults` the model and
effort of every sub-agent step that sets none, `flow` the folders, the tier, the gates and the caps. When there is no
config, use the defaults in [../setup/references/config.yml](../setup/references/config.yml) and suggest `/setup`
once.

**Calling a step's sub-agent.** Agent tool, `subagent_type` = the step's `agent` (for `build`: the builder's, else
the step's). When the session has no such agent type and its name starts with `pereroncito:` (the files were
copied into `.claude/` instead of installed), use the name without the prefix. `model` and `effort`: the builder's,
else the step's, else `defaults`; leave a value out when it is `inherit` or empty, and the agent runs on the
session's. The prompt is a file path plus a few lines, never the conversation:

```
<Mode>: <the spec or brief path>. Feature file: <path>.
Skills to use: <the step's skills, plus the builder's for plan, build and review; or "none">.
Rules to follow: <the builder's rules files, or "the project's CLAUDE.md">.
Builder: <name>, paths <paths>, checks <checks>, final checks <final_checks>, tracking <flow.tracking>.   (plan, build, review)
Passes due: <the required reviews, in order, e.g. review, security>.   (review)
Lessons: read the `## <step>` section of <flow.dir>/lessons.md (lines tagged [<builder>] or untagged).
Return at most 15 lines; the first line is DONE, DONE_WITH_CONCERNS, NEEDS_CONTEXT or BLOCKED.
```

**Configured skills give the method, the flow keeps the order.** A step's skill decides *how* the step is done.
When it says to save elsewhere, commit, open a PR or go on to another skill, don't: the result goes into the flow's
files and the flow continues. Say so in the prompt of every agent you give a skill to.

## Sub-agents
- A sub-agent starts cold: everything it needs is in the file its prompt names. Never paste the conversation.
- Whoever builds an increment doesn't review it. The reviewer knows only the spec, the feature's Decisions and
  Acceptance, the rules and the code.
- Sub-agents can't ask the user. They return a question with a recommendation; you ask, write the answer into the
  file, and launch again.
- Independent briefs go out in one message, so they run in parallel; on `flow.tier` `economy`, one at a time.

## Files
In `flow.dir` (default `.claude/flow`):
- `features/<slug>.md`: the feature file, the memory of the feature. Decisions are written when they are made, so
  any later session continues from it. Template: [references/feature-template.md](references/feature-template.md).
- `features/<slug>/I<n>-<name>.md`: one spec per increment, its contract and its log. Its `status` says what
  happens next. Template: [references/spec-template.md](references/spec-template.md).
- `features/<slug>/I<n>/evidence.md`: what the builder ran and showed at the end of the increment.
- `lessons.md`: what earlier features taught each step, under `## plan`, `## build`, `## review`,
  `## investigate` (written by `/retro`, only with the user's yes).

## Arguments
- `list`: the features in `features/` with their status and their next step.
- `resume <slug>`: read the feature file. Before execution, continue at its first unticked step. In execution,
  read each unfinished spec's `status` and continue from it ([references/execute.md](references/execute.md)):
  a spec that has a Technical plan is never planned again.
- `pr <number or URL>`: the optional pull request review ([references/pr-review.md](references/pr-review.md)).
- A path to a `.md` file: that file is the request.
- Anything else: a new feature, in words.

## Where the steps are
Read the file for the phase you are in, once, when you reach it:
- [references/plan.md](references/plan.md): 1. Orient, 2. Understand, 3. Gate P1 (scope), 4. Increments and plans,
  Gate P2, 5. Start.
- [references/execute.md](references/execute.md): 6. The increment loop and its gate, 7. Close.
- [references/pr-review.md](references/pr-review.md): only for `pr`.

## Rules
- Gates are the user's. An approval counts only in the user's own words or a clicked option; an approval with a
  requested change is a change request. "Do the whole feature" sets the goal, not permission to skip gates. A gate
  is skipped only where the feature's `gates` (chosen at Start) say so, and the close then shows what passed on its
  own and asks for the feature's approval.
- Messages stand alone: lead with the gate, the evidence and the one question.
- Never present a check as passed that didn't run. Never weaken a test or a rule to get green without saying so.
- Keep the conversation out of the files and the files current: if the session ends now, the next one continues.
