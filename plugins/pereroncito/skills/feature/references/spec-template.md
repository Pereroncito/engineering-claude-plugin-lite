---
feature: <slug>
increment: I1
title: <what it does, in a few words>
builder: <a builder name from the config>
depends_on: []
status: planning        # planning | planned | building | reviewing | fixing | evidence | gate | done | parked | blocked
round: 1
review_rounds: 0
base:                   # the snapshot taken when the build starts
blocked:                # the question, when status is blocked
risk:                   # high when you or the review raise it; wins over the plan's Risk line
risk_why:               # who raised it and why
passes:                 # this round's reviews that passed: review, security, architecture
---

# Goal
<One or two sentences: what a user can do after this increment that they couldn't before.>

# Acceptance
<Statements a user or a test can check, each observable. Copied from the feature file and narrowed to this increment.>
- ...

# Scope
In: <what this increment changes>. Out: <what it leaves for later increments or never>.

# Decisions
<The feature's decisions that bind this increment, with their dates.>

# Technical plan
(The planner fills this in: under about 1,500 words, the code named, not written.)
## Files
<Each file to create or change, with what changes and why; every existing path checked against the real tree.>
## Steps
<In order. Each small enough to check.>
## Tests
<Each test by name, what it sets up, and its assertions (the values that must hold). A test that can't fail is not a test.>
## Expected results
<Each check with the result that counts: a planned test fails before the change (and why) and passes after; each of the builder's checks green.>
## Review focus
<At most 5 inputs or failures the spec implies but no acceptance statement names (an empty list, a double submit,
an expired session, a limit), each with the behaviour expected. Each one has a test under Tests.>
## Size
S | M | L, and why.
## Risk
Risk: high - <reasons> | Risk: low

# Changes
(Rounds after a gate's change request, newest last: `round <n> (base <snapshot>): <the request in the user's words>`.)

# Report
(The builder: what changed with files and numbers; `Red first:` per new behaviour, the test and a line of its failing
output; `Red check:` the new tests run at the round's base (the exit and its failing line, the files, the command); the checks and their results; deviations from the plan and why; what it couldn't check; open questions with a
recommendation.)

# Review
(The reviewer's rounds, newest last.)
