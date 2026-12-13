# junhahyung/claude-skill-overleaf

URL: https://github.com/junhahyung/claude-skill-overleaf
Commit: 7f1a10b
License: MIT (LICENSE file, Copyright 2026 Junha Hyung)
Category: Submission, Formatting & Conversion

## What it is
A skill for reading and editing Overleaf projects through Overleaf's git bridge, with an optional read-only MCP server. It covers token setup, cloning, a pull, edit, commit, push loop, and a recipe for adding a conference rebuttal template.

## Worth borrowing
- Pull before every edit, and never force-push to a shared remote. The skill says Overleaf merges pushes but does not rebase them, and that a force push can wipe co-author edits made in the web editor. Our skill has no rule about the user's collaborators touching the same `.tex` file. Source: SKILL.md, "Writing" and "Things to avoid".
- When importing a template, do not overwrite the user's `main.bib`. Diff shared filenames first and copy only files that are missing or that differ in a way the user wants. Source: SKILL.md, "adding a conference rebuttal", step 3. This is useful for `rabbit-papers` when it scaffolds files into an existing manuscript.
- Keep a template-placeholder marker (`TODO REBUTTAL`) and tell the user to replace it. Our checker already treats `[MISSING: ...]` as P0, so the idea is covered.

## Anti-slop we are missing
Nothing new. The repository is workflow plumbing and contains no writing rules.

## Scripts and resources
None worth reopening. The repository has no scripts, only SKILL.md and README.md.

## Leave behind
- The skill tells the reader to put the token in `~/.overleaf-token` and embeds it in `.git/config` of each clone. That is a known trade-off of git-over-HTTPS auth, and the skill does say not to paste the remote URL into chat.
- The MCP install step contains a placeholder (`<MCP_REPO_URL>`, "maintainer fills this in before sharing"). The appendix cannot be followed as written.
- Narrow to Overleaf. The rebuttal recipe names ECCV 2026 and a third-party template repo.

## Red flags
None seen. The skill asks the user for a token only through the normal setup flow and does not send it anywhere except git.overleaf.com. It does tell the agent to clone a third-party template repository, which is a normal action for this workflow and is not an injection.

## Read
- SKILL.md (all 231 lines)
- README.md: not opened

Verdict: low
