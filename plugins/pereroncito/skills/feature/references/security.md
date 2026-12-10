# Security pass

The reviewer's checklist in Security mode, run on an increment whose risk is high once its review has passed (on
`flow.tier` `balanced` and `maximum`). It looks only at what the increment changed, and only through this list: the
review already covered the rest. An item the change doesn't reach is `n/a`, one line.

- **Authorisation.** Every new or changed endpoint, handler, job, command or query checks who is asking and that
  they may act on this record, not only that they are signed in. Blocks: a path that skips the check, or checks
  sign-in where ownership or a permission is needed.
- **Input at the edge.** What arrives from outside (a request, an uploaded file, a message, a webhook, a URL
  parameter) is validated where it enters: type, size, allowed values. Blocks: unvalidated input that reaches a
  query, a file path, a shell, a template or a redirect.
- **Injection.** Queries take parameters; shell commands, paths and HTML are never built by joining strings with
  input. Blocks: any place where input becomes code, a path or markup without the library's escaping.
- **Secrets and personal data.** No key, token or password in code, tests, fixtures, logs, error messages or URLs;
  personal data is stored, logged and returned only where the spec says. Blocks: a secret in the diff, or personal
  data in a log line, an error or a response that doesn't need it.
- **Money, credits and other counted things.** Granting or spending is decided on the server, inside one
  transaction, and is idempotent: a retry, a double submit or a replayed webhook changes nothing twice. Blocks: a
  way to be charged or granted twice, or a client-supplied amount that is trusted.
- **Cost per caller.** A public path that sends mail or messages, spends money or runs heavy work has a limit per
  caller. Blocks: one caller able to run up unbounded cost.
- **New dependencies.** Each one is pinned, comes from the ecosystem's usual registry, and is needed. Blocks: an
  unpinned or unknown-source package on a path that handles any of the above.

A finding names the file and line, what an attacker or a retry could do, and what would be right.
