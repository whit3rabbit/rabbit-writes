# charliehotel/oh-my-hermes-for-legal-researcher

URL: https://github.com/charliehotel/oh-my-hermes-for-legal-researcher
Commit: 19753b0
License: Apache 2.0 (LICENSE)
Category: Discipline-Specific Packs

## What it is
A single Hermes Agent skill for US statute, regulation, and case law research. It is a port of the shared research-methodology layer from Anthropic's claude-for-legal project, plus a Federal Register API workflow and a reference note on open-source code as trade secret.

## Worth borrowing
- Per-citation provenance tags. Each cite carries the tool that found it, such as `[Federal Register]` or `[web search, verify]`. Our `rabbit-papers` says "cite only what somebody has read" but does not record where a cite came from. A tag like this would make the `--lookup` output easier to act on. Source: `research/us-legal-research/SKILL.md`, "Source Tags".
- A reviewer note prepended to each deliverable, listing sources used, count of unverified items, and the one or two things to check first. Our `rabbit-papers` review mode gives findings, not a short provenance header. Source: `SKILL.md`, "Workflow 2".
- Element chart with a gap list as the priority output. Each element gets a state (supported, partial, disputed, gap), and the gap list leads. Low fit for papers, but it maps onto our claim and evidence map. Source: `SKILL.md`, "Claim/Element Chart".

## Anti-slop we are missing
Nothing new. The skill has no prose-quality rules beyond the disclaimer lines, and our catalog already covers the disclaimer-style tics it uses.

## Scripts and resources
- `research/us-legal-research/references/open-source-trade-secret-cases.md`: a short case list. Do not reuse it without checking each cite (see below).

## Leave behind
- Every case in the reference file is tagged `[web search, verify]`, and the file was written by a subagent that searched the web. The reporter cites (for example "2018 WL 3954210") have no links and nothing in the repo lets a reader check them.
- The Oracle v. Google entry describes a trade-secret holding. The file gives no pin cite or quote for it, and from general knowledge that case turned on copyright. I could not confirm either reading from the repo, so treat the entry as unverified.
- The skill says Hermes `web_extract` falls back to DuckDuckGo. That is a claim about another product, and the repo cites no source for it.
- The Korean text in `SKILL.md` is a second language for an English-speaking reader. That is fine for the author and not a defect, but nothing in the repo says which language the agent should answer in.
- Routing every URL through `r.jina.ai` sends the page addresses, and so the research queries embedded in them, to a third-party proxy. The skill presents this as "free, no key" and does not mention the data flow.

## Red flags
- Network calls: `curl` to `r.jina.ai` and to `federalregister.gov` and `courtlistener.com` (the last only with a token). The Federal Register calls are read-only. The `r.jina.ai` proxy is a third party that sees every fetched URL.
- Injection text: none seen.
- Fabricated claims: not proven, but the case list is unsourced beyond "web search, verify", so treat it as unverified.

## Read
- `README.md` (full)
- `research/us-legal-research/SKILL.md` (full)
- `research/us-legal-research/references/open-source-trade-secret-cases.md` (full)
- `README.ko.md` not read. The English README covers the same content.

Verdict: low
