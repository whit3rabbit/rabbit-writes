# internscience/scp

URL: https://github.com/internscience/scp
Commit: cea5398
License: conflicting. The README badge and section say Apache 2.0. The LICENSE file is MIT with the line "Copyright (c) 2024 Anthropic, PBC". Ask the owner before relying on either.
Category: Discipline-Specific Packs

## What it is
Science Context Protocol, a set of about 210 skills that call remote MCP tools for chemistry, biology, drug discovery, and some physics and engineering calculations. Each skill is a short `SKILL.md` with a Python client. Almost none of it concerns writing.

## Worth borrowing
- Stable locators for every retrieved passage. The Sciverse skill returns a `doc_id` and `chunk_id` with each hit, and a byte-range read that returns the source text at that range. Why: `rabbit-reads` and `rabbit-papers` cite by file and line, which breaks when a source is re-chunked. A locator that can be read back and compared is a cleaner check on whether a note still matches its source. Source: `skills/sciverse-academic-retrieval/SKILL.md`. Overlaps with the quote-offset idea in `fw1201__tw-research-skills`, so treat the two as one item.
- Search results carry the access route. The same skill separates structured metadata search, semantic chunk retrieval, and figure fetch, so a claim can say which route found it. Why: this is the same question as the access level in the other repo. Low priority.

## Anti-slop we are missing
Nothing new. There is no prose-level guidance in the skills I read.

## Scripts and resources
- `skills/sciverse-academic-retrieval/SKILL.md`: locator design, read once. Its "citation-grade" label is the vendor's claim, not something I tested.
- `skills/meta-analysis-execution/SKILL.md`: the workflow steps only. Not enough for a verdict on the method.

## Leave behind
- Most skills are wrappers over remote calls for arithmetic, such as absolute error and mean square in `statistical_error_analysis`. Those are a dependency on a server for work a local script does in one line.
- The license conflict above.
- Many skills repeat one client class with a different server URL. About 210 near-copies of one template is not a library.
- Platform-specific: SCP Hub keys, InternScience server paths, and the Chinese-hosted endpoints.

## Red flags
- Data egress by design, not injection. Each skill sends a request to a remote gateway (`scp.intern-ai.org.cn`) with an `SCP-HUB-API-KEY` header. Any research text a user pastes into one of these tools leaves the machine. Our tools should not route manuscripts through a remote endpoint without the author knowing.
- Unverified claims: the "citation-grade" and "2200+ tools" wording comes from the README and the Sciverse description, not from anything I checked.
- License mismatch, above. A MIT file with an Anthropic copyright line in a repository that is not Anthropic's is worth a question, not an accusation.

## Read
- `README.md` (first part, and the license section)
- `LICENSE`
- `skills/sciverse-academic-retrieval/SKILL.md`
- `skills/meta-analysis-execution/SKILL.md`
- `skills/statistical_error_analysis/SKILL.md`
- Directory listing of `skills/` (names only)

Verdict: low
