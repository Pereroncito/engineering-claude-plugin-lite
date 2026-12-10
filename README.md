# Pereroncito Engineering Lite

The `pereroncito` plugin for Claude Code, by Kirill Kolesnik ([Pereroncito](https://github.com/Pereroncito)).

A feature flow for [Claude Code](https://claude.com/claude-code) that keeps you in charge and the main session light.
You plan the feature together; then it is built in small increments, and each one is **planned**, **built** and
**reviewed cold** by separate sub-agents, with **your approval** between them.

It doesn't replace the plugins you already use. A small config file says which agent, skill, model and effort each
step uses, so the flow can run Superpowers' TDD, Matt Pocock's grilling, or your own agents inside its order and gates.

Markdown only: no scripts, no hooks, nothing to install but the files. It runs on macOS, Linux and Windows, and the
whole plugin fits in an email attachment.

```
/pereroncito:feature add CSV export to the reports page

 understand ─► P1 scope ─► increments + plans ─► P2 ─► for each increment:
 (research,                 (one spec each,             plan ─► build ─► cold review ─► evidence ─► your gate
  interview)                 a planner per spec)                  ▲          │ blocking
                                                                  └── fix ◄──┘
                                                      ─► close ─► optional PR review, optional retro
```

## Why this shape
- **Fresh context per job.** Every sub-agent starts cold with one file: the increment's spec. The conversation never
  leaks into it, so it can't build on what was only said, and your main session never fills up with code.
- **Whoever builds doesn't review.** The reviewer knows the spec, the decisions and the code, nothing else. It reads;
  it doesn't run tests. The tests and checks run while building, and once more on the final files after the last
  review round, right before your gate.
- **Small increments with gates.** Each increment works end to end and is shown to you with its evidence. You
  approve, ask for a change, or park it. You can let the safe ones pass on their own ([Tiers and
  gates](#tiers-and-gates)), but the feature is never done without your words.
- **Tests first, and the red is shown.** The builder takes one behaviour at a time: a test that fails on its
  assertion, then just enough code to pass it, then a tidy-up with every test green. Before handing over, it runs the
  new tests in a throwaway git worktree of the files as they were when the round started, where they must fail, and
  writes that result in its Report as the **red check**. A test that passes there doesn't test the change, and the
  reviewer blocks it. A fix of a behaviour finding gets its own failing test and red check.
- **Plans you can check.** A planner writes each increment's Technical plan against the real files: the files, the
  steps, the tests with their assertions, the expected results, and a short "review focus" of the edge cases the
  reviewer checks first. It names the code instead of writing it, in under about 1,500 words.
- **Cheap small changes.** A rename or rewording you ask for at a gate is a light round: the builder makes it and
  runs the checks, with no cold review. Several requests go into one round. The builder that made a round also
  fixes it and makes its evidence, so it doesn't read the code twice.
- **Files are the memory.** The feature file and the specs carry the decisions and each increment's status, so any
  session continues where the last one stopped (`resume`), and nothing is planned or built twice.
- **Retro lessons per step.** `/retro` turns what cost a round into a check, a rule, or a one-line lesson for the one
  step that needs it. The plan step reads only its planning lessons; the review step only its own.

## Tiers and gates
Two settings decide how much the flow spends and how often it stops for you. Both live under `flow:` in the config;
setup asks for them.

**Risk.** Each plan ends with `Risk: high - <reasons>` or `Risk: low`. High means the increment touches
authentication or permissions, money or credits, a migration or existing data, a public contract (an API, an event,
a schema, a file format), concurrency, or secrets and personal data. You can raise it at the plan's approval ("I3 is
risky"), and the reviewer flags a change that should have been high; nothing lowers it after that. A plan without
the line counts as unknown.

**`flow.tier`: which reviews run.**

| Tier | Adds |
|---|---|
| `economy` | Nothing: one review per round, and one agent at a time, research and planning included |
| `balanced` (default) | A **security pass** after the review, for a high risk |
| `maximum` | A security and an **architecture pass** for a high risk, one more review round before it asks you, a mutation run at the evidence step (with a builder's `mutation` command), and a **regression run** of every check and a review of the whole feature's diff before the close |

The passes read only what the increment changed, each through its own checklist
([security](plugins/pereroncito/skills/feature/references/security.md),
[architecture](plugins/pereroncito/skills/feature/references/architecture.md)). A fix sends the increment back
through every pass.

**`gates`: which increments stop for you,** chosen per feature at its start (the default is `flow.gate`):

| `gates` | Stops at |
|---|---|
| `every` (default) | every increment |
| `risky` | an increment whose risk is high or unknown, or whose builder has `visual: true` (a UI you judge by looking) |
| `end` | none: you see them all at the close |

A light round always stops: you asked for it, and no review read it. An increment that passes on its own is written
to the gate log as `auto:`, and the close shows those first, with their evidence, and asks you to approve the
feature. The old values `increment` and `feature` still work, as `every` and `end`.

## Install
As a plugin, from GitHub:

```
/plugin marketplace add Pereroncito/engineering-claude-plugin-lite
/plugin install pereroncito@engineering-claude-plugin-lite
```

Or copy the files (no marketplace access needed, e.g. on a managed laptop): put
`plugins/pereroncito/skills/*` into your project's `.claude/skills/` and `plugins/pereroncito/agents/*`
into `.claude/agents/`. The commands are then `/feature`, `/investigate`, `/retro`, `/setup`, and the flow finds the
agents by their plain names.

Then, in your project: `/pereroncito:setup`.

## Setup on an existing project
`/pereroncito:setup` is made for big, established codebases (a multi-module Maven or Gradle build, a Python
monorepo, a Django app). It reads; it changes nothing but the flow's config, and it installs nothing itself.
1. **Finds the parts.** From the build files and CI, the modules a change usually stays inside, grouped into a few
   builders, each with its paths and its rules (`CLAUDE.md`, the linter configs). You confirm the grouping.
2. **Measures the checks.** The compile, lint, type and test commands the project already uses, each run once and
   timed. A check that fails on today's code is left out (it would block every increment). A slow one gets a scoped
   form for every build (one module, one marker) and its full form as a `final_check`, run once per increment
   before your gate.
3. **Looks at your other plugins.** For each step, what fits from the skills your session has, and for what's
   missing, the exact install commands (Superpowers, Matt Pocock's skills, a language server for your stack).
   It offers to allow the check commands in `.claude/settings.json`, so they don't prompt every run.
4. **Models, tier and gates.** One question each: models per step, the tier (which reviews run), which increments
   stop for you, who commits.
5. **Writes and verifies** `.claude/flow/config.yml`: every agent and skill exists, every path exists, every check
   is green. `/pereroncito:setup check` runs that verification again later.

Parts of it alone: `setup builders`, `setup steps`, `setup models`, `setup plugins`.

## Commands
| Command | What it does |
|---|---|
| `/pereroncito:feature <what to build>` | The whole flow, from the first question to the close |
| `/pereroncito:feature resume <slug>` | Continues a feature from its files, in a new session |
| `/pereroncito:feature list` | The features and their next step |
| `/pereroncito:feature pr <number>` | Optional: a cold review of a pull request, and each of its comments checked against the code, with drafted replies (needs `gh`) |
| `/pereroncito:investigate <bug or question>` | Reproduces a bug and finds its root cause, with options and a recommendation; changes nothing |
| `/pereroncito:retro <slug>` | After a feature: at most three lessons or checks, written only if you pick them |
| `/pereroncito:setup` | Writes or updates the config |

## The config
`.claude/flow/config.yml`. Every key is optional; [the full reference](plugins/pereroncito/skills/setup/references/config.yml)
lists them with their defaults.

```yaml
defaults: { model: sonnet, effort: medium }    # every sub-agent step that sets none (or `inherit`: the session's)

steps:                                         # one name per step, used everywhere
  interview: { skills: [mattpocock-skills:grilling] }                       # main session
  plan:      { skills: [superpowers:writing-plans], model: opus, effort: high }  # sub-agent
  build:     { skills: [superpowers:test-driven-development] }               # sub-agent, every builder
  review:    { agent: my-reviewer, model: opus, effort: high }               # sub-agent

builders:                                      # the build step, one per part of the codebase
  - name: api
    paths: ["services/api/"]
    rules: ["services/api/CLAUDE.md"]
    checks: ["cd services/api && pytest -q"]
  - name: web
    paths: ["apps/web/"]
    skills: ["my-react-standards"]
    checks: ["npm --prefix apps/web test", "npm --prefix apps/web run build"]
    final_checks: ["npm --prefix apps/web run e2e"]   # slow: once per increment, before the gate
    visual: true                                      # seen, not read: it stops under gate: risky

flow:
  tier: balanced                     # or `economy` / `maximum`: which reviews run
  gate: every                        # or `risky` / `end`: which increments stop for you
  tracking: none                     # or `commits`: builders commit locally
  review_rounds: 3                   # blocking rounds before it asks you
```

The steps and who runs them:

| Step | Runs in | Default agent |
|---|---|---|
| `brainstorm`, `interview`, `retro` | the main session, with you | (none: a skill at most) |
| `research` | a sub-agent | `pereroncito:researcher` |
| `plan` | a sub-agent per increment | `pereroncito:planner` |
| `build` | a sub-agent per increment, per builder | `pereroncito:builder` |
| `review` | a sub-agent per increment | `pereroncito:reviewer` |
| `investigate` | a sub-agent | `pereroncito:investigator` |

The lessons file uses the same names (`## plan`, `## build`, `## review`, `## investigate`), and each step reads
only its own heading.

More in [examples/](examples/): a minimal config, one with Superpowers, a monorepo, a multi-module Maven project,
a Django project with uv, and a FastAPI service with every step spelled out.

**Skill names** are the ones your session lists: an installed plugin's skill has its plugin's prefix
(`superpowers:writing-plans`, `mattpocock-skills:grilling`), a skill in `.claude/skills/` has none.

**A configured skill gives the method; the flow keeps the order.** When a skill says to save its plan elsewhere, commit,
or go on to the next skill, the flow's agents don't: the result goes into the spec and the flow continues. A skill
that runs a whole workflow on its own doesn't fit a step; `setup` says so.

**Models.** Each sub-agent call passes its step's `model` and `effort` (a builder's own, else the step's, else
`defaults`); `inherit` uses the session's. The main session's model is the one you choose with `/model`.

## Files
Everything lives in `.claude/flow/` (commit it to share specs with your team, or ignore it to keep them private):

```
.claude/flow/
  config.yml
  lessons.md                          ## plan / ## build / ## review / ## investigate
  features/<slug>.md                  the feature: request, decisions, scope, acceptance, steps, gate log
  features/<slug>/I1-<name>.md        an increment's spec: its contract, plan, report, review rounds, status
  features/<slug>/I1/evidence.md      the checks and how each acceptance statement is shown
  features/<slug>/research/           research briefs and their answers
  investigations/<slug>-<date>.md
```

An increment's `status` drives the flow: `planning → planned → building → reviewing ⇄ fixing → evidence → gate →
done` (or `parked`, `blocked`); a high risk adds a security and, on `maximum`, an architecture pass between
`reviewing` and `evidence`; a light round goes from `building` straight to `gate`. A resumed session reads it and
continues; a spec with a plan is never planned again. That is also why a long session is worth ending: at a gate,
the flow suggests `resume <slug>` in a new session once its context has grown, and nothing is lost.

## What it doesn't do
It is the lite version: the rules are instructions to the agents, not enforced by hooks. A reviewer is told not to
edit code, and a builder to stay inside its paths; nothing stops them technically. The red check is the builder's
own run, written in its Report: the reviewer reads it, but nothing re-runs it. There's no dashboard, no
recording, and no deploy step. If you need hard guarantees, add your own hooks (Claude Code's `PreToolUse`) next to
it.

## Data and network
The plugin has no server and no connectors, and keeps nothing outside your project: its features, specs, evidence
and lessons are files in `.claude/flow/` (or the `flow.dir` you set). It reaches other services only here:
- **Web search and fetch.** The `research` and `investigate` steps may search the web and read pages (library and
  API documentation), with Claude Code's WebSearch and WebFetch tools: the search words and the page addresses go
  out, under your Claude Code permissions.
- **GitHub, read-only.** `/pereroncito:feature pr` reads the pull request, its diff, comments and checks with your
  signed-in `gh` CLI. It posts nothing: replies are drafted for you to post.
- **Your project's own commands.** Builders run the checks in your config, and the investigator runs the project to
  reproduce a bug; whatever those commands reach (a package registry, a local dev server) is up to them.

The full statement is in [PRIVACY.md](PRIVACY.md).

## Contributing
Issues and pull requests are welcome. `python3 tests/check.py` checks the files (front matter, links, the config
reference); CI runs it on every push.

## License
[Apache-2.0](LICENSE). Keep the [NOTICE](NOTICE) file in copies and forks.
