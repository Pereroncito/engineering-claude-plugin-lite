# Changelog

## 0.4.1
- The examples, the config reference and the README name no other plugin's skills: each one is a placeholder
  (`"<plugin>:<interview-skill>"`) for a skill your session lists, and `/setup steps` proposes the real ones.
  `examples/with-superpowers.yml` is now `examples/with-other-plugins.yml`.
- The config reference quotes its agent names (`agent: "pereroncito:researcher"`), so a config copied from it
  parses in strict YAML.

## 0.4.0
- **Tiers.** `flow.tier` (`economy`, `balanced`, `maximum`; default `balanced`) decides which reviews run. Each plan
  now ends with a `Risk:` line, and a high risk gets a security pass after the review on `balanced`, plus an
  architecture pass on `maximum`, each through its own checklist (`security.md`, `architecture.md`). `maximum` also
  allows one more review round, runs a builder's `mutation` command at the evidence step, and ends the feature with
  a regression run: every check, and a review of the whole feature's diff. `economy` adds nothing and runs one
  agent at a time.
- **Gates per feature.** Start asks which increments stop for you: `every`, `risky` (high or unknown risk, or a
  builder with `visual: true`) or `end`, written as `gates:` in the feature file; `flow.gate` is the default. An
  increment that passes on its own is logged as `auto:`, shown first at the close, and the feature waits for your
  approval there. A light round always stops. `gate: increment` and `gate: feature` still work, as `every` and `end`.
- You can raise an increment's risk at P2; the reviewer flags one that should be high, and the flow raises it. A fix
  or a change round clears the passes, so every required review sees it.
- The retro counts gates asked against passed on their own, and what the extra passes found.

## 0.3.2
- Setup suggests plugins only from the official plugin directory. It no longer gives the commands to add another
  marketplace; skills from elsewhere (Matt Pocock's, for example) stay as examples of what to look for, and skills
  you already have in `.claude/skills/` work as before.

## 0.3.1
- Setup recommends Matt Pocock's `grilling` for the interview step. `grill-me` and `grill-with-docs` set
  `disable-model-invocation`, so only you can start them and a step can't load them; setup now says so for any such
  skill. The examples and README name `grilling`.
- A new example: a FastAPI service with its own `.venv`, every step's agent, model and skills written out.

## 0.3.0
- The builder works one behaviour at a time: a test that fails on its assertion (not on a missing import), just
  enough code to pass it, then the next; with every test green it tidies what it wrote.
- Red check: the builder runs the new tests in a throwaway git worktree of the round's base, with the project's
  ignored folders linked in, where they must fail, and writes the result as `Red check:` in the Report. A fix takes
  its own snapshot, and a behaviour finding gets its failing test and red check too.
- The reviewer blocks new behaviour without a Red first line or Red check, a check that passed at the base, and a
  `none` for a behaviour a test could show.

## 0.2.1
- The plugin is shown as Pereroncito Engineering Lite (its commands keep the `pereroncito:` prefix), by Kirill
  Kolesnik (Pereroncito).

## 0.2.0
- Plans stay under about 1,500 words and name the code instead of writing it, even when a configured skill (such as
  Superpowers' `writing-plans`) would put the code in.
- Light rounds: a rename or rewording asked at a gate is built and checked without a cold review. Requests that
  arrive while a round runs join it instead of opening another.
- Fix, evidence and change rounds continue the round's builder (SendMessage) when it ran in this session; a
  continued builder reads only what's new in the spec.
- At a gate, once per session, the flow suggests `resume <slug>` in a new session when the context has grown.

## 0.1.0
- The feature flow: understand, scope gate, increments with a planner each, plan gate, then per increment build,
  cold review, evidence and your gate; resume from the files; optional PR review.
- Investigate, retro (lessons per step) and setup skills. Setup finds a big project's parts, measures its checks,
  and says which other plugins each step would use, with the commands to install them; `setup check` verifies.
- `final_checks`: slow commands run once per increment, before the gate.
- Five generic agents: researcher, investigator, planner, builder, reviewer.
- `.claude/flow/config.yml`: one entry per step (agent, skills, model, effort), builders per part of the codebase.
