# Privacy policy

Pereroncito Engineering Lite (the `pereroncito` plugin for Claude Code). Last updated: 2026-12-07.

## What the author collects
Nothing. The plugin has no server, no telemetry, no analytics and no connectors or MCP servers. It is a set of
instructions (Markdown files, a manifest and a config reference) that Claude Code reads; the author receives no data
from anyone who installs it.

## What the plugin handles, and where it stays
The plugin works on your project: it reads your code, your project's rules (such as `CLAUDE.md`) and your flow config,
and it writes its own files (features, specs, evidence, research notes and lessons) into `.claude/flow/` in your
project, or the folder you set as `flow.dir`. Those files stay on your machine, in your project, until you delete
them or commit them to your own repository.

The plugin does not ask for, collect or store personal data such as names, emails or addresses. The one place it
reads names is the optional pull request review, which reads the pull request's comments and their authors (below) to
check them against the code. It saves the pull request's title, description, diff and its own review in `reviews/` in
your flow folder, and sends them nowhere.

## When data leaves your machine
- **Web search and fetch.** The `research` and `investigate` steps may search the web and read pages, usually library
  and API documentation, with Claude Code's WebSearch and WebFetch tools. The search words and the page addresses go
  to the search provider and to those sites, under your Claude Code permissions.
- **GitHub, read-only.** `/pereroncito:feature pr` reads a pull request, its diff, comments and checks with your own
  signed-in GitHub CLI (`gh`). It posts nothing; it drafts replies for you to post.
- **Your project's own commands.** Builders run the checks in your config, and the investigator runs your project to
  reproduce a bug. Whatever those commands reach (a package registry, a local dev server) is up to them.

Credentials are never sent anywhere by the plugin. During the red check, a builder links your project's ignored files
(such as `.venv`, `node_modules` or `.env`) into a temporary local copy of the project so the tests can run there,
then removes the links; nothing leaves your machine.

## Claude Code itself
Claude Code sends your conversation, including what the plugin's agents read, to Anthropic to run the model. That is
governed by Anthropic's terms and privacy policy, not by this plugin: <https://www.anthropic.com/legal/privacy>.

## Children
The plugin is a software development tool and is not intended for users under 18.

## Changes and contact
Changes to this policy are made in this file, and its history is in the repository. Questions: open an issue at
<https://github.com/Pereroncito/engineering-claude-plugin-lite/issues>.
