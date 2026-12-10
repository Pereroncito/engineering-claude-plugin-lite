# Execute: the increment loop, the gate, the close

Read when the user chose to start, or when a resumed feature is in execution.

## 6. The increment loop
Take the increments in order (respecting `depends_on`), one at a time. For each, read its spec's `status` and do
what the table says, until it reaches `gate`. A resume is the same: the status says where it stands. On `flow.tier`
`economy` no agents run side by side anywhere in the flow, research and planning included: never in parallel.

| `status` | Who acts | Do |
|---|---|---|
| `planning` | `plan` | Plan it (plan.md step 4.3). It has no Technical plan yet; nothing else plans. |
| `planned` | you, then `build` | Take a **snapshot** (below), write it as `base:` and set `status: building`. Launch the spec's builder: "Build mode: `<spec>`. ..." |
| `building` | `build` | A resume: launch the builder again with "Continue the build of `<spec>`: read its Report first." |
| `reviewing` | `review` | Launch the first required review (below) not yet in the spec's `passes`: "Review mode: `<spec>`.", "Security mode: `<spec>`." or "Architecture mode: `<spec>`.", with `Passes due:` the required list. None due (every required review is in `passes`, after notes were accepted or the tier changed): set `evidence`. Nothing from this conversation or from the builder's summary goes into it. |
| `fixing` | `build` | **Continue the round's builder** (SendMessage) when it ran in this session, else a fresh one (after a resume): "Fix mode: `<spec>`: fix the blocking findings of the newest round under `# Review`" (a Round, a Security pass or an Architecture pass). It knows the code, so it doesn't read it all again. |
| `evidence` | `build` | First the required reviews again: one not in `passes` (the risk was just raised) sets `reviewing`. Then the round's builder, the same way: "Evidence mode: `<spec>`.", with a `Mutation: <the builder's mutation command>` line on `maximum` for a high risk when the builder has one. Then read `I<n>/evidence.md` yourself: a check that failed, or an acceptance statement without a line, goes back to the builder. |
| `gate` | the user, or no one | Whether it stops, then the gate, below. |
| `blocked` | the user | Ask the question in the spec's `blocked:` line, write the answer into the spec, set the status it names. |
| `parked`, `done` | — | the next increment |

**Required reviews.** `review` always. On `flow.tier` `balanced` or `maximum`, when the risk is high (the spec's
`risk:` when set, else the plan's `Risk:` line), then `security`; on `maximum`, then `architecture`. On `economy`,
and for a risk that is low or unknown, `review` alone. A light round needs none, unless the builder finds it needs
more and sends it to `reviewing`. After each review returns, read its newest round for a `Risk should be high` note:
write `risk: high` and the note as `risk_why`, so the next decision counts the passes the raised risk adds. A risk is
never lowered after P2.

**The caps.** Each blocking round, of any of the reviews, adds 1 to `review_rounds`. When it reaches
`flow.review_rounds` (default 3; +1 on `maximum`) and a review still blocks, stop and ask the user, in this order:
**amend the spec** (the findings show it was wrong), **accept the findings as notes** (write that under the round,
add that review's name to `passes`, and go on with the next review due, or `evidence` when none is), or **park the
increment**. Two hand-offs in a row that return `NEEDS_CONTEXT` for the same question: ask the user.

**A pass is for the code it read.** A fix, a change round, or a fix at the evidence step changes the code the passes
were given for, so each of them starts with an empty `passes`, and every required review sees the change. A
blocking review clears nothing: the passes go when the builder changes the code.

**Tests run twice, not every round.** The builder runs the increment's tests and the builder's `checks` while
building and fixing. The reviewer runs none: it reads the code and the Report's results. All the `checks`, and the
slow `final_checks` (the full suite, integration tests), run on the final files in evidence mode, after the last
review round and before your gate. When one fails there, the builder fixes it, empties `passes` and sets
`reviewing`, so the reviews see the fix.

**Snapshot.** A git tree of the working files (untracked included, ignored left out, nothing staged or committed),
taken from the repository root:

```bash
i="${TMPDIR:-/tmp}/flow-index-$$"; cp "$(git rev-parse --git-path index)" "$i" 2>/dev/null; GIT_INDEX_FILE="$i" git add -A . && GIT_INDEX_FILE="$i" git write-tree; rm -f "$i"
```

What changed since: run it again and `git diff <base> <now>` (add `--stat` for the list). With
`flow.tracking: commits` the builder commits, and the same command still works across commits. Outside git, write
the time instead, and the reviewer lists the files modified since.

## The gate
**Does it stop?** Read the feature file's `gates` (empty: `flow.gate`; `increment` reads as `every`, `feature` as
`end`, anything else as `every`):
- `every`: it stops.
- `risky`: it stops unless the risk is `low` and the builder doesn't have `visual: true` (unknown risk stops).
- `end`: it doesn't stop.
- A light round always stops, whatever `gates` says: the user asked for the change, and no review read it.
- So does any round after the first (`round:` above 1): a change asked for at a gate, at the close, or by the
  regression run is shown on its own.

At any gate the user can change the feature's gates ("from now on, risky only"): rewrite `gates:` in the feature
file and add the change to its Decisions. It counts from the next increment.

When it doesn't stop, do what **approve** does below (without the offer to commit), and write the Gate log row with
the verdict `auto: risk <low|high|unknown>, gates <gates>` and the review rounds in Notes. Then the next increment.
Every increment that passed this way is shown at the close, and the feature isn't done until the user approves it
there.

When it stops, show, in one message that stands alone: the increment and its acceptance, the evidence (`evidence.md`:
the checks and how each acceptance statement is shown), the review's result (rounds, notes left, or "a light round:
no cold review"), what wasn't verified. Ask "Approve I<n> (<title>)?" with the options **approve**, **request a
change**, **park**.
- **Approve:** `status: done`, tick it in the feature file, log it in the Gate log. With `tracking: commits` the
  commits are already there; with `none`, the user commits when they want (offer to). Then the next increment.
- **A change:** add a `round <n+1> (base <snapshot>): <the request in the user's words>` line under Changes, set
  `round: <n+1>`, `review_rounds: 0`, empty `passes`, `status: building`, and launch the builder (continue it when it
  ran in this session): "Build mode: `<spec>`: round <n+1>." The reviewer reviews that round's changes; the builder
  makes again only the evidence the change can affect.
  - **One round per batch.** Several requests in one answer are one round. A request that arrives while a round is
    still running joins it: send it to that round's builder (SendMessage) and add it to the round's line, rather
    than opening another round after it.
  - **A light round** for a change that only renames or rewords: names, messages, comments, docstrings, formatting,
    a constant's value, with no new behaviour, branch, state or data, and no public contract (an API, a schema, a
    file format). Write `(light)` at the end of the round's line, and the prompt is "Light mode: `<spec>`: round
    <n+1>." The builder makes it, runs the checks and the tests, updates the evidence and sets `gate`: no cold
    review. If it finds the change needs more than that, it sets `reviewing` and says why. The first build of an
    increment always gets a review.
- **Park:** `status: parked` with the reason; the user can come back to it.

**Keep the session light.** Once per session, at a gate, when this session also ran the planning or has run two
increments, add one line before the question: its context has grown, so every turn rereads it; `resume <slug>`
(`/pereroncito:feature resume <slug>`) in a new session continues from the files, at a fraction of the cost.

## 7. Close
When every increment is `done` or `parked`:
1. **Regression run**, on `flow.tier` `maximum` only. Each builder that built an increment, one after another:
   "Regression mode: `features/<slug>/regression.md`." Then the `review` step on the whole feature: "PR mode:
   `features/<slug>/regression.md`, the diff from the first increment's `base` to a snapshot now
   (`git diff <base> <now>`): what the increments broke in each other and in the code around them." A failing
   check or a blocking finding becomes a change round of the increment that owns the file (a new small increment
   when none does), through the loop as usual, and the close starts again after it.
2. **Summary** into the feature file: what changed, each acceptance statement and where it is shown, what wasn't
   verified, what was parked.
3. **The feature's approval**, when any increment passed without stopping (an `auto:` row in the Gate log): show
   those increments first, each with its evidence path, review rounds and notes, then ask "Approve <feature>?" with
   **approve** and **request a change**. A change is a change round of the increment it belongs to, which stops at
   its gate this time. With an approval (or when every increment stopped at its own gate), set `status: done` and
   stop.

Then offer, once each and as options, not gates:
- **A pull request review** when a PR is open: `/feature pr <number>` ([pr-review.md](pr-review.md)).
- **A retro**: `/retro <slug>` reads the feature's record, finds what cost a round, and proposes at most three
  lessons or checks for the next feature, written only if the user picks them.
