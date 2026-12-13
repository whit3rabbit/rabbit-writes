# zimoliao/scholaraio

URL: https://github.com/zimoliao/scholaraio
Commit: 0068154
License: MIT (LICENSE file)
Category: Skill Suites

## What it is

ScholarAIO, a Python CLI and agent harness that keeps a local library of papers (an index database, full text, and metadata) and exposes search, reading, citation check, writing, and review helpers to a coding agent. Its agent skills live under `.claude/skills/` (about 40 folders, reached through the `skills` symlink). The writing-related ones are a router, citation check, prose polish, and review response. The repo is large, and most of it is library management, OCR, and patent tooling.

## Worth borrowing

- Give a citation three states, not two. VERIFIED means one match in the library. AMBIGUOUS means several. NOT_IN_LIBRARY means the library does not hold it, which is a prompt to the user and not a verdict on the paper. Source: `.claude/skills/citation-check/SKILL.md`, CLI table. Our `--lookup` returns found or unknown. The third state is the honest middle for a paper the author has not stored anywhere.
- When the user holds the cited paper, check the sentence against its text, not just its metadata. Source: same file, "Layer 3" (content consistency). This is the context check. It needs a local copy of the source, so it fits only when the user has one.
- Flag five or more citations on one point, where most are not directly on it, and suggest trimming. Source: same file, "常见问题模式." A script can count citations per sentence. Our engine has no citation-density check.
- Report a metadata mismatch with the corrected value beside it, such as a year off by one or a wrong first author. Source: same file, "METADATA MISMATCH." Our `--lookup` reports existence only. This is the same gap the nature-skills repo points at, and this repo shows the output shape.
- For the rebuttal mode we have deferred, use this structure. Sort each comment into major, minor, positive, or question. Reply as agree and revise, partly agree with evidence, or politely push back with evidence. Quote each change with its page and line. Source: `.claude/skills/review-response/SKILL.md`, steps 1 to 3.

## Anti-slop we are missing

Nothing new in English. The English tells in `.claude/skills/writing-polish/SKILL.md` (throat-clearing openers, stacked connectives, "paving the way," signposting such as "this section discusses") are already in our patterns 21, 24, and 56 and in our tier-1 phrase list.

Chinese only, reported separately:
- The verb 进行 used in front of a noun where the noun alone works (for example, "进行研究" for "研究"). A script can count it. Our lexicon is English, so this does not carry over.
- Stock Chinese openers and significance lines ("值得注意的是," "具有重要的理论意义和实践价值"). The same idea as our English phrase lists, in Chinese.

## Scripts and resources

- `scholaraio/services/citation_check.py`: `extract_citations` and `check_citations`. The author-year regexes and the local-index check. Worth reopening for the three-state logic.
- `.claude/skills/citation-check/SKILL.md`: the three-state table and the layer structure.
- `.claude/skills/review-response/SKILL.md`: the comment classes and reply strategies for the rebuttal mode.

## Leave behind

- The statement in `citation-check/SKILL.md` that about 40 percent of citations in AI-written text are hallucinated. It is unsourced in the file. Do not repeat it.
- The library, GUI, OCR, Zotero, and patent provider stack. Out of scope for a writing plugin.
- The "Research Insights" module, which tracks search and read behavior. I did not check whether it sends data anywhere. We would not ship it.
- `scrub` (metadata repair with `.scrubbed` markers) is library hygiene, not writing.

## Red flags

- `scholaraio/services/ingest_metadata/_abstract.py`, around lines 236 to 273: when a DOI page returns Cloudflare 403, the code retries with `curl_cffi` to impersonate a browser TLS fingerprint. The code comment calls it a "Cloudflare bypass." That is bot-detection evasion in shipped code. Our rules bar bypassing bot detection. Do not adopt.
- A pattern scan of the Python, Markdown, JSON, YAML, TOML, and shell files found 16 "bypass" hits. Only the Cloudflare one is an access-control bypass. The rest are internal names.
- No injection text seen in the skill files I read.

## Read

- `README.md` (first 1,800 characters)
- `STRATEGY.md` (first 1,500 characters)
- `.claude/skills/academic-writing/SKILL.md` (first 3,000 characters)
- `.claude/skills/citation-check/SKILL.md` (first 3,000 characters)
- `.claude/skills/writing-polish/SKILL.md` (first 2,800 characters)
- `.claude/skills/review-response/SKILL.md` (first 2,200 characters)
- `.claude/skills/scrub/SKILL.md` (first 2,000 characters)
- `scholaraio/services/citation_check.py` (function docstrings and regex headers)
- `scholaraio/services/ingest_metadata/_abstract.py` (lines 230 to 275)
- Pattern scan for bypass, telemetry, analytics, and paywall terms (search only)

Verdict: low
