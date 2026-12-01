# Execute: the increment loop, the gate, the close

Read when the user chose to start, or when a resumed feature is in execution.

## 6. The increment loop
Take the increments in order (respecting `depends_on`). For each, read its spec's `status` and do what the table
says, until it reaches `gate`. A resume is the same: the status says where it stands.

| `status` | Who acts | Do |
|---|---|---|
| `planning` | `plan` | Plan it (plan.md step 4.3). It has no Technical plan yet; nothing else plans. |
| `planned` | you, then `build` | Take a **snapshot** (below), write it as `base:` and set `status: building`. Launch the spec's builder: "Build mode: `<spec>`. ..." |
| `building` | `build` | A resume: launch the builder again with "Continue the build of `<spec>`: read its Report first." |
| `reviewing` | `review` | Launch the `review` step: "Review mode: `<spec>`." Nothing from this conversation or from the builder's summary goes into it. |
| `fixing` | `build` | "Fix mode: `<spec>`: fix the blocking findings of the newest Review round." |
| `evidence` | `build` | "Evidence mode: `<spec>`." Then read `I<n>/evidence.md` yourself: a check that failed, or an acceptance statement without a line, goes back to the builder. |
| `gate` | the user | The gate, below. |
| `blocked` | the user | Ask the question in the spec's `blocked:` line, write the answer into the spec, set the status it names. |
| `parked`, `done` | — | the next increment |

**The caps.** Each blocking review round adds 1 to `review_rounds`. When it reaches `flow.review_rounds` (default 3)
and the review still blocks, stop and ask the user, in this order: **amend the spec** (the findings show it was
wrong), **accept the findings as notes** (write that under the Review round, set `evidence`), or **park the
increment**. Two hand-offs in a row that return `NEEDS_CONTEXT` for the same question: ask the user.

**Tests run twice, not every round.** The builder runs the increment's tests and the builder's `checks` while
building and fixing. The reviewer runs none: it reads the code and the Report's results. All the `checks`, and the
slow `final_checks` (the full suite, integration tests), run on the final files in evidence mode, after the last
review round and before your gate. When one fails there,
the builder fixes it and sets `reviewing`, so the reviewer sees the fix.

**Snapshot.** A git tree of the working files (untracked included, ignored left out, nothing staged or committed),
taken from the repository root:

```bash
i="${TMPDIR:-/tmp}/flow-index-$$"; cp "$(git rev-parse --git-path index)" "$i" 2>/dev/null; GIT_INDEX_FILE="$i" git add -A . && GIT_INDEX_FILE="$i" git write-tree; rm -f "$i"
```

What changed since: run it again and `git diff <base> <now>` (add `--stat` for the list). With
`flow.tracking: commits` the builder commits, and the same command still works across commits. Outside git, write
the time instead, and the reviewer lists the files modified since.

## The gate
Show, in one message that stands alone: the increment and its acceptance, the evidence (`evidence.md`: the checks
and how each acceptance statement is shown), the review's result (rounds, notes left), what wasn't verified. Ask
"Approve I<n> (<title>)?" with the options **approve**, **request a change**, **park**.
- **Approve:** `status: done`, tick it in the feature file, log it in the Gate log. With `tracking: commits` the
  commits are already there; with `none`, the user commits when they want (offer to). Then the next increment.
- **A change:** add a `round <n+1> (base <snapshot>): <the request in the user's words>` line under Changes, set
  `round: <n+1>`, `review_rounds: 0`, `status: building`, and run the loop again. The reviewer reviews that
  round's changes; the builder makes again only the evidence the change can affect.
- **Park:** `status: parked` with the reason; the user can come back to it.

With `flow.gate: feature`, increments go from `evidence` straight to `done` and the user sees one gate at the end,
with every increment's evidence in it.

## 7. Close
When every increment is `done` or `parked`: write a summary into the feature file (what changed, each acceptance
statement and where it is shown, what wasn't verified, what was parked), set `status: done`, and stop.
Then offer, once each and as options, not gates:
- **A pull request review** when a PR is open: `/feature pr <number>` ([pr-review.md](pr-review.md)).
- **A retro**: `/retro <slug>` reads the feature's record, finds what cost a round, and proposes at most three
  lessons or checks for the next feature, written only if the user picks them.
