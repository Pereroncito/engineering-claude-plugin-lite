# Pull request review (optional)

`/feature pr <number or URL>`: a cold review of a whole pull request, yours or someone else's, plus its comments and
checks. It needs the GitHub CLI (`gh`) signed in; without it, ask the user for the diff and the comments.

1. **Fetch:** `gh pr view <pr> --json title,body,baseRefName,headRefName,files,comments,reviews` and
   `gh pr diff <pr>` into `<flow.dir>/reviews/PR-<number>.md` (title, body, the diff's file list) and
   `PR-<number>.diff`. `gh pr checks <pr>` for the CI state.
2. **Review, cold:** the `review` step in PR mode: "PR mode: `<flow.dir>/reviews/PR-<number>.md`, diff in
   `PR-<number>.diff`." The reviewer reads the feature file and specs when the PR belongs to a feature of this flow,
   else the PR's description is the spec. It writes its round into the PR file.
3. **The comments:** check each open reviewer comment against the code yourself, or with one `research` brief
   when there are many: **valid** (a fix is needed), **partly** (say which part), or **not valid** (say why, with the
   code line). Never agree with a comment you haven't checked.
4. **Report** to the user: the review's blocking findings and notes, each comment with its verdict, the failing
   checks, and a drafted reply per comment. Post nothing: the user posts, or tells you to.
5. **Fixes:** a fix the user wants goes through the loop as a change round of the increment it belongs to, or as a
   new small increment when it belongs to none.
