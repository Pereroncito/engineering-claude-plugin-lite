---
name: retro
description: After a feature, find what cost review rounds or gate changes and propose at most three lessons or checks for the next one, each written to the step that will use it, only if the user picks it.
argument-hint: "<slug> [slug ...] | prune"
disable-model-invocation: true
---

# Retro

A retro turns what went wrong in a finished feature into something the next one does differently: a check that
catches it, a rule, or a lesson for the one step that needs it. With a skill for the `retro` step in the config, use it
for the conversation; the facts and the destinations below still hold.

## 1. The facts, from the files
For each slug: the feature file (Decisions, Gate log, Summary) and every spec in `features/<slug>/`: the Review
rounds and their blocking findings, the Changes rounds (what the user asked to change at a gate), the `blocked:`
questions, findings accepted as notes, parked increments, and the Report's deviations. Then how the tier and the
gates worked: the increments that stopped at a gate against those that passed on their own (`auto:` in the Gate log),
the extra passes (each Security pass and Architecture pass round and what it found), the risks raised during the
build (`risk_why`), and the surviving mutants in the evidence. Cite each fact as `<spec file>:<line>`. A fact you
can't cite isn't one.

## 2. What cost the most
Rank, most costly first:
1. **A lesson that didn't work:** a finding that a line in `lessons.md` was meant to prevent.
2. **Escaped the reviewer:** a problem the user found at a gate that the review passed, or at the close in an
   increment that passed without a gate (the gates were looser than this feature needed).
3. **Repeated:** the same kind of finding in two or more increments or rounds.
4. **Planned wrong:** a deviation or a `blocked:` question that the plan should have seen.
5. **One-off:** the rest. Usually not worth a lesson.

## 3. First, the guardrail that should have caught it
For each of the top items, ask what would have stopped it *without anyone remembering*: a check command in the
builder's `checks` (a lint rule, a test, a type check), a rule in `CLAUDE.md` or a builder's `rules` file, a heading
in the spec template, a config value (`review_rounds`, a builder's `paths`, `visual`, `flow.tier`, `flow.gate`). A
guardrail beats a lesson; a lesson is for what no check can see.

## 4. Where each one goes
| What | Where |
|---|---|
| A check | the builder's `checks` in `.claude/flow/config.yml` |
| A rule of the code | `CLAUDE.md`, or the builder's `rules` file |
| A lesson for planning | `lessons.md` under `## plan` |
| A lesson for building | `lessons.md` under `## build` |
| A lesson for reviewing | `lessons.md` under `## review` |
| A lesson for investigating | `lessons.md` under `## investigate` |

Each step reads only its own heading, so a lesson goes under one. Tag it `[<builder name>]` when it holds for one
builder only; untagged lines hold for all. Each line: `- <the lesson, as an instruction> (from <slug>, <spec>:<line>)`.

## 5. Ask once, write only what is picked
Propose at most three, each with its fact, its destination and the exact line. Ask once (multiple choice; none is a
fine answer). Write the picked ones, then `<flow.dir>/features/<slug>/retro.md`: the facts, the ranking, what was
proposed and what was picked. Nothing is written unasked.

## prune
When a reader has more than `flow.lessons_per_reader` lines (default 15; an untagged line counts for every builder):
list the lines of that heading with how often each was cited by later retros, and propose which to drop or merge.
Write only what the user picks.
