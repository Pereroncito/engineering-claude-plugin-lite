# Plan: from a request to approved increments

Read when a feature starts, or when a resumed feature hasn't reached execution.

## 1. Orient
1. The config (see SKILL.md) and the project's `CLAUDE.md`. State the builders you'll use in one line.
2. **Open features.** `features/` in `flow.dir`: if the request continues one, resume it instead.
3. Create `features/<slug>.md` from [feature-template.md](feature-template.md): a short kebab-case slug, the request
   in the user's words, `status: understanding`.

## 2. Understand
1. **Research, in parallel.** What you need to know before you can ask good questions: where the code for this lives,
   what exists to reuse, a library's or an API's rules, a ticket's history. One brief per question to the
   `research` step, each answered in at most 30 lines with file paths or links. Write each brief to
   `features/<slug>/research/<n>-<topic>.md` and give the agent that path; it writes its answer under the brief.
   Copy what matters into the feature file's Context. On `flow.tier` `economy`, launch them one at a time, each
   research agent taking every brief that is ready: slower, but one agent's cost at a time.
2. **Brainstorm** (only when the `brainstorm` step has a skill, or the request is an idea rather than a feature): use that
   skill to explore the options with the user. Stop when one direction is chosen.
3. **Interview.** With a skill for the `interview` step, use it. Otherwise: one question at a time, each with your
   recommended answer first and why, about what the code and the research can't answer: behaviour, edge cases,
   limits, what's out. Stop when the Decisions cover the scope; don't ask what you can look up.
   Write every answer into Decisions as it comes (date, decision, why).

## 3. Gate P1: scope
Write into the feature file: **Scope** (in, out), **Acceptance** (statements a user or a test can check, each one
observable) and the open questions you'd answer with a recommendation. Show the user the scope and the acceptance
and ask "Approve the scope of <feature>?". Tick the step and log it in the Gate log.

## 4. Increments and plans
1. **Split** the feature into the smallest increments that each work end to end and can be shown: a vertical slice,
   not a layer. Each increment has one builder from the config (match the files it touches to the builders'
   `paths`), its acceptance statements, and what it depends on. The first one is the thinnest path that proves the
   approach. More than about 7 increments: the feature is two features.
2. **Write one spec per increment** from [spec-template.md](spec-template.md), `status: planning`. Goal, Acceptance,
   Scope and the Decisions that bind it come from the feature file. The Technical plan stays empty.
3. **Plan, in parallel.** For each spec, the `plan` step, in one message: "Plan mode: `<spec path>`. Feature
   file: ..." with the step's skills and the builder's `skills` and `rules`. The planner fills the Technical plan
   (files, steps, tests with their assertions, expected results, review focus, size) verified against the real files,
   and sets `status: planned`. Return values over 15 lines are a sign to narrow the brief. On `economy`, plan the
   specs one at a time.
4. **Check every plan yourself** (it is short): it covers each acceptance statement, stays in scope, touches only
   its builder's paths, and matches the Decisions. A plan that contradicts another one or the feature goes back to
   its planner (the `plan` step) with the contradiction, once; then ask the user.
5. **Gate P2.** Show the increments as a table (id, title, builder, size, risk, depends on) with one line per plan,
   and ask "Approve the increments and plans of <feature>?". A change: edit the spec, re-plan only what it touches.
   The risk is the plan's `Risk:` line (none: unknown). The user can raise it ("I3 is risky": write `risk: high` and
   their words in `risk_why`) or lower a mark the planner set ("I2 is low": `risk: low`); nothing else lowers it.

## 5. Start
Ask once: **start now**, **start later** (the files carry everything to another session), or **change the
order**. Tick the choice in the feature file. Never start the first increment without that answer.
In the same question, the feature's `gates`, which increments stop for the user (default `flow.gate`; the old
values read as `increment` = `every`, `feature` = `end`):
- `every`: each increment stops at its gate (recommended until the flow has earned trust in this project);
- `risky`: only an increment whose risk isn't low, or whose builder has `visual: true`; the others pass on their own;
- `end`: none stops; every increment is shown at the close.

Whatever they choose, a light round always stops: the user asked for it at a gate, and it had no cold review.
Write the answer as `gates:` in the feature file's front matter.
With `flow.tracking: commits`, say which branch the builders commit on (create it if the user agrees).
