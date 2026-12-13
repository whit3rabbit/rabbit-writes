# zhangny301/citation-assistant

URL: https://github.com/zhangny301/citation-assistant
Commit: 748dbf7
License: none found (no LICENSE file). README says MIT. Treat as all rights reserved until the author confirms.
Category: Reference & Citation Management

## What it is

A skill for Codex, Claude Code, and Cursor that searches Semantic Scholar and falls back to CrossRef on persistent HTTP 429. It also looks up venue quality (CCF, JCR, impact factor), author H-index, and DOI-to-BibTeX, and writes a Chinese recommendation report. Bash, curl, jq, and sqlite3.

## Worth borrowing

- **Fall back only on the exact failure, and label every result with its source.** The fallback runs only when the final response after retries is HTTP 429. Auth errors, network errors, and empty results do not switch sources, so they are not hidden. Each result carries `source`, `search_method`, and `fallback_reason`. Our `paper_check.py --lookup` gives up on a host after 403/429 or repeated failures (`skills/rabbit-papers/scripts/lookup.py`, `Client.get`), but it has no per-result source label for a fallback. Worth adopting if we ever add a literature search. Source: `docs/s2-rate-limit-diagnosis.md`, "最终行为", and README "Search during persistent HTTP 429 responses".
- **Keep the API key out of argv.** `scripts/s2_request.sh` writes the `x-api-key` header to a private temp file and passes `-H @file` to curl, so it does not show in `ps`. Useful if any of our tooling ever sends a key.
- **Parse `Retry-After` in both forms, with a cap.** The script takes seconds or an HTTP date, tries GNU `date` then BSD `date` (macOS), and refuses to wait past a configured maximum. The file is the final header block only, because a proxy can prepend CONNECT headers. Our `lookup.py` uses a fixed per-host gap and no `Retry-After`.
- **Write the diagnosis down, including what you could not confirm.** `docs/s2-rate-limit-diagnosis.md` lists what is confirmed (a 403 with a bad key versus a 200 with a good one), what is not (whether the 429 is quota or server capacity), and the experiments that were rejected. The practice is worth copying for any `paper_check` network behavior we debug.

## Anti-slop we are missing

Nothing new. The skill is about retrieval. Its one prose rule, "do not write the claim from a candidate you have not read," is already our "a record that exists does not support a claim" rule in `argument.md`.

## Scripts and resources

- `scripts/s2_request.sh`: shared transport with bounded retries, the temp-file key, and `Retry-After` parsing. Worth reopening.
- `scripts/search_papers.sh`: the fallback entry point and the rule that only the final 429 switches sources.
- `docs/s2-rate-limit-diagnosis.md`: the diagnosis log. Written in Chinese, short.

## Leave behind

- **Scoring by venue and author prestige.** The quality score weights impact factor at 30 percent (IF times 5, capped), citations at 20 percent, year at 10 percent, and first-author H-index at 10 percent. A citation is for support, not for prestige. Ranking candidates this way rewards famous venues over the paper that says the thing. We should not adopt any of it.
- **Recommending by arXiv citation count.** An arXiv paper with fewer than 100 citations is marked `caution`. That threshold is arbitrary and it penalizes new work.
- **Bulk-retrieve then filter locally.** The SKILL.md recommends the bulk endpoint to cut request counts. But its own 429 guidance says switching to bulk does not guarantee relief (SKILL.md, "429 Rate Limit", step 2), and the diagnosis log found that batch follow-up requests kept returning 429. The claim that bulk helps is unproven in their own data.
- **Chinese-language report format** is tied to the author's use. The report template itself is fine in English.
- **Chinese-only versus carries over.** Carries over to English: the fallback rule, the per-result source labels, the key-in-header handling, and the `Retry-After` parsing. Chinese-only: the Chinese report template, the Chinese diagnosis log, and the CCF and CAS tier data, which is a China-specific venue ranking.

## Red flags

Network calls are the product, and every one is documented: `api.semanticscholar.org`, `api.crossref.org`, `doi.org`. The S2 key is sent only to Semantic Scholar. I read the header handling in `s2_request.sh` and found no other destination for the key. Nothing I opened asks the model to act on text in the repository. The README links a Xiaohongshu post as a tutorial, which is marketing, not a claim we rely on.

## Read

- `SKILL.md` (full)
- `README.md` (full)
- `docs/s2-rate-limit-diagnosis.md` (full)
- `scripts/s2_request.sh` (lines 1-80)
- Grepped for URLs and key handling across `scripts/`

Not opened: the other shell scripts, `tests/`, `data/`, `README.zh-CN.md`.

Verdict: medium
