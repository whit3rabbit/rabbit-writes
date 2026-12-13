# yorkeccak/scientific-skills

URL: https://github.com/yorkeccak/scientific-skills
Commit: 0428355
License: MIT (2026, Valyu AI)
Category: Literature Search & Discovery

## What it is

Thirteen skills that send a natural-language query to Valyu's hosted semantic search API. Each skill targets one source (PubMed, arXiv, bioRxiv, medRxiv, ChEMBL, DrugBank, ClinicalTrials.gov, FDA labels, Open Targets, patents), and three aggregate several of them. Each skill ships a bash wrapper and a Node script. There is no writing guidance.

## Worth borrowing

Nothing new.

The one design point that might transfer is the aggregate skill pattern: one skill that fans a query across sources and returns one JSON shape with a `source` field on each row. Source: `skills/literature-search/SKILL.md`, "Output Format". Our `rabbit-reads` and `rabbit-papers` do not search, so this does not change anything we ship. It would matter only if we add a `--lookup`-style search that covers more than Crossref and arXiv.

## Anti-slop we are missing

Nothing new. The repository has no prose rules and no checks on prose.

## Scripts and resources

- `skills/literature-search/scripts/search.mjs`: the Node client. Sends queries to `https://api.valyu.ai/v1/search`, reads the key from `VALYU_API_KEY` or `~/.valyu/config.json`, and writes that file on `setup`. Worth reopening only if we build a search client, and then for its key handling, not its search logic.

## Leave behind

- Each `SKILL.md` locates its script with `find ~/.claude/plugins/cache -name "search" -path ...` and takes the first match. A glob like that can pick up a different tool named `search`. Our skills use paths relative to `${CLAUDE_PLUGIN_ROOT}` for this reason.
- The API key is written in plain text to `~/.valyu/config.json`. The `SKILL.md` asks the user to paste the key into chat and then has the agent run `search setup <key>` with it. The key therefore lands in the shell command and the transcript. Safer: the user runs the setup line once in their own terminal.
- Marketing claims in the README: "Access to ALL scientific literature", "zero API complexity". The repository does not show coverage numbers and does not say what the semantic ranking was tested against.
- Every skill repeats the same paragraph of "Why This Skill is Powerful". No evidence sits under it.
- Full-text retrieval and figure links come from a third party. The files read do not say what license applies to the returned full text, which matters for anyone who quotes it.

## Red flags

- Every search sends the user's query to a third-party host, `api.valyu.ai`. The README discloses the vendor, but no skill says that queries leave the machine.
- Credential handling: the paste-the-key-in-chat flow above, and the key kept in plain text under the home directory.
- Path discovery by a broad `find` over the plugin cache, described above.

No telemetry, analytics, or instructions aimed at a model beyond the search workflow were seen in the files read.

## Read

- README.md (first 2,500 characters and the last 1,500)
- skills/README.md (first 1,500 characters)
- skills/literature-search/SKILL.md
- skills/arxiv-search/SKILL.md (first 2,000 characters)
- skills/pubmed-search/SKILL.md (first 1,500 characters)
- skills/literature-search/scripts/search (wrapper)
- skills/literature-search/scripts/search.mjs (grep for network, storage, and setup lines only)

Not opened: the other eight source skills and their scripts, the demo files, and the plugin manifests.

Verdict: none
