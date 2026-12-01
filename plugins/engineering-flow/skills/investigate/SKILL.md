---
name: investigate
description: Find out why a bug happens or answer a question about the project with the investigate step's sub-agents from the flow config, in a report with the root cause, options and a recommendation. Use for /investigate or when asked why something happens.
argument-hint: "<the bug or the question>"
---

# Investigate

You orchestrate; the `investigate` step's sub-agent (from `.claude/flow/config.yml`; the feature skill says how to
call a step) reproduces and finds the cause. Nothing in the product changes in an investigation: a fix is a feature.

1. **Brief.** Ask at most two questions the user can answer and the code can't (what they saw, where, since when).
   Write `<flow.dir>/investigations/<slug>-<YYYY-MM-DD>.md`: the symptom in the user's words, what they expect, where
   it happens, what's ruled out, and the question to answer.
2. **Investigate.** One `investigate` sub-agent with the brief's path, the step's skills, and the rules of the
   builder whose paths hold the code. Two competing explanations: two briefs (one per hypothesis) in one message,
   so they run in parallel. A question that needs reading only (a library's behaviour, the history of a ticket) goes
   to the `research` step instead.
3. **Check, don't trust.** Read the findings: a root cause without `file:line` or without proof goes back once with
   what is missing.
4. **Report** in one message that stands alone: the root cause (`file:line`, the proof), what else it affects, the
   options with their cost and risk, your recommendation, and what wasn't verified.
5. **Offer** the fix as a feature: `/feature <the report's path>` starts from the report's recommendation, so the
   research is already done.
