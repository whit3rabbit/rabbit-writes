# RetrogradeLabs/lune-mcp-server

URL: https://github.com/RetrogradeLabs/lune-mcp-server
Commit: 35a11bd
License: MIT (Copyright 2026 Retrograde Labs)
Category: Literature Search & Discovery

## What it is

The npm package and client config for the hosted Lune Research MCP server. Lune is a commercial service that indexes full text from top-tier venues. The server exposes 13 tools for searching papers, reading full text, and walking citation graphs. Hosted access uses OAuth or a Lune access key, and a stdio package runs the same tools locally. Not a skill: it is a tool server.

## Worth borrowing

Nothing new. The README says answers "cite each paper by title, authors and venue," which is the rule that references come from the index and not from memory. We already have it (`rabbit-papers`, the citation rule in `references/related-work.md`).

## Anti-slop we are missing

Nothing new.

## Scripts and resources

None worth reopening. `src/runtime-defaults.json` and `lhm.plugin.json` are config. I did not open them.

## Leave behind

- A paid, hosted index. Using it would make `rabbit-papers` depend on a vendor's corpus and account.
- Marketing tone in the README ("the official Lune Research MCP server," "top-tier venues") with no coverage numbers.

## Red flags

- The hosted endpoint has a `request_capability` tool. Per the README, it sends a capability request to Lune's analytics, "once Lune has confirmed the user has not opted out." That is telemetry to the vendor when a client calls it. An agent would send a summary of what it needed and could not find. Worth knowing before enabling the hosted server.
- The README tells the user to put a key in an environment variable and pipe it to curl through stdin. That is a sound habit, and I note it only because it is an instruction to the user.
- No injection text seen in the README or `SECURITY.md`. `SECURITY.md` is a normal disclosure policy.

## Read

- `README.md` (first 100 lines)
- `SECURITY.md` (full)

Not read: `server.json`, `lhm.plugin.json`, `package.json`, `tsconfig.json`, `src/runtime-defaults.json`. No source code was in the batch list.

Verdict: none
