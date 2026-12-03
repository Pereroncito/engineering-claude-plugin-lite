# Changelog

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
