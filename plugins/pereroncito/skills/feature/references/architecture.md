# Architecture pass

The reviewer's checklist in Architecture mode, run on `flow.tier` `maximum` on an increment whose risk is high,
after its review and its security pass. It asks whether the change sits well in the codebase as it will be after
the next increments, looking only at what the increment changed and only through this list. An item the change
doesn't reach is `n/a`, one line.

- **Placement.** The change lives where the rules files and the existing code put this kind of thing. Blocks: a
  second home for something the project already has one place for.
- **Boundaries.** Modules use each other through their public interfaces; dependencies point the way the project's
  layering says. Blocks: reaching into another module's internals or tables, a new import the rules forbid, or a
  cycle.
- **Contracts.** A changed API, event, file format or schema stays compatible with what already uses it, or is
  versioned, and every user of it in the repository is updated in the same increment. Blocks: a breaking change
  with a consumer left behind or no version.
- **Migrations.** They run in order, work on the data that already exists, keep the version still running working
  while they roll out (add first, remove later), and have a stated way back. Blocks: a destructive step with no way
  back, or one the running version can't survive.
- **Shared code.** A helper, base class or config changed for one caller still does the right thing for every
  other caller. Blocks: another caller's behaviour changed with no test of it, or a flag that exists for one
  caller.
- **State and ordering.** It is clear where each piece of state lives and who writes it; concurrent writers are
  ordered or merged. Blocks: two writers to the same record without a lock, a version or a transaction.

Not a block, a note: a shape the next increments will have to undo, with what would avoid it.

A finding names the file and line, what breaks or gets harder, and what would be right.
