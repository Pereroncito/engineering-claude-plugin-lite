# Changelog

## 0.1.0
- The feature flow: understand, scope gate, increments with a planner each, plan gate, then per increment build,
  cold review, evidence and your gate; resume from the files; optional PR review.
- Investigate, retro (lessons per step) and setup skills. Setup finds a big project's parts, measures its checks,
  and says which other plugins each step would use, with the commands to install them; `setup check` verifies.
- `final_checks`: slow commands run once per increment, before the gate.
- Five generic agents: researcher, investigator, planner, builder, reviewer.
- `.claude/flow/config.yml`: one entry per step (agent, skills, model, effort), builders per part of the codebase.
