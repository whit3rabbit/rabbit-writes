# Weizhena/Deep-Research-skills

URL: https://github.com/Weizhena/Deep-Research-skills
Commit: 6ce38f6
License: MIT
Category: Reading, Summarization & Q&A

## What it is

A two-phase research workflow for Claude Code, OpenCode, and Codex. The first phase drafts an outline from model knowledge and checks it with a web search agent. The second phase fills a structured JSON schema for each item, validates the JSON, and writes a Markdown report. English and Chinese versions are included.

## Worth borrowing

- Validate the output shape and refuse anything unexpected. The validator accepts one `fields.yaml` shape and exits with an error on any other, so it cannot pass with zero fields. Our validator's own tests already cover this idea (`scripts/test_validate_checks.py`), so this is a confirmation rather than a new idea. Source: `skills/research-en/research/validate_json.py`, `load_fields_yaml()`.
- Make a field required by default and let a schema opt out. The validator treats every field as required unless the schema marks some with an explicit `required:` key. That fits our "smallest change" habit. Source: the same function's docstring.
- Stop for the user between stages. The research skill asks the user to confirm the outline (`AskUserQuestion`) before the search agent runs. Source: `skills/research-en/research/SKILL.md`, Steps 1 and 2.

## Anti-slop we are missing

Nothing new for prose. The repository writes research reports, not prose.

## Scripts and resources

- `skills/research-en/research/validate_json.py`: the strict schema check. Worth a second look if we add a JSON schema for `rabbit-reads` or `rabbit-papers` outputs.
- `tests/test_validate_json_schemas.py`: tests that the validator rejects bad shapes. Same idea as our validator's test file.

## Leave behind

- The report generator skips any field marked `[uncertain]`, and it skips anything listed in an `uncertain` array. The gap disappears from the report, so a reader cannot see it. Our guardrail 3 in `rabbit-papers` says limitations and negative results stay in the text. This is the same failure, in a report.
- Citation counts, impact factors, and h-index are listed as relevance signals in the academic module. Those numbers say little about whether a paper is right.
- The web search agent is set to `opus` in its frontmatter. I did not see a cost estimate in the files I read.
- The English and Chinese copies differ in size (`validate_json.py` is 8274 bytes in English and 8183 in Chinese), so they can drift without a check.

## Red flags

None seen. The web search agent asks for source links, and it says to mark unverified claims. The academic module tells the agent to find "legal paper download sources," which is a request to fetch full text, but it says "legal" and does not ask for piracy sources. The install steps copy files into `~/.claude/agents` and `~/.config/opencode`, which is expected for a plugin like this.

## Read

- `README.md` (lines 1 to 60)
- `skills/research-en/research/SKILL.md` (full)
- `skills/research-en/research-report/SKILL.md` (first 70 lines)
- `skills/research-en/research/validate_json.py` (first 50 lines)
- `agents/web-search-agent.md` (first 80 lines)
- `agents/web-search-modules/academic-papers.md` (full)
- Searched the tree with `st` for injection phrases and network calls. Not every hit was opened.

Verdict: low
