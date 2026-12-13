# ammawla/encode-toolkit

URL: https://github.com/ammawla/encode-toolkit
Commit: 36836c8
License: AGPL-3.0 (GNU Affero General Public License)
Category: Discipline-Specific Packs

## What it is

An MCP server and Claude plugin for genomics data from the ENCODE project. It has 47 skills, covering search, download, seven analysis pipelines, cross-references to 14 databases, and a `scientific-writing` skill that generates methods sections, figure legends, and data availability statements from a logged analysis record. Its methods generator is the part with a writing angle.

## Worth borrowing

- Generate the methods text from a logged run record, not from memory. The `scientific-writing` skill builds methods from the provenance chain that the `data-provenance` skill writes during each run, so every number traces to a logged step. Our `argument.md` asks that every number trace to a script, log, or cited source, but we have no tool that builds the methods paragraph from a log. Possible addition for `rabbit-papers`: a `[MISSING]` check that compares the methods section against a run record. Source: `skills/scientific-writing/SKILL.md`, "Overview".
- Extend the cited-work check beyond retraction. The `publication-trust` skill checks article types for retractions, published errata, and expressions of concern, and then looks for later studies that failed to reproduce the key finding. The first item is what `alterlab-citation-verifier` also does. The errata and expression-of-concern types are an extra category our `--lookup` plan would not capture. Source: `skills/publication-trust/SKILL.md`, "Step 1" and "Trust Assessment Framework".
- A starting trust level with an explicit default. The trust framework starts every paper at "standard" and says absence of evidence is not evidence of absence. That is the same stance as our `[MISSING]` and `unknown` verdicts. Nothing to adopt, only a confirmation. Source: same file, "Trust Assessment Framework".

## Anti-slop we are missing

Nothing new. The methods templates are fill-in-the-blank paragraphs that the skill says "read like a real methods section". That is the template-phrase pattern we already flag (#39), and a generated methods paragraph would hit it.

## Scripts and resources

- `skills/scientific-writing/SKILL.md`: the required-fields table (library prep, replicates, read length, reference genome, accession numbers). Useful as a checklist for a methods section in any quantitative field, but our `method.md` already asks for sample sizes, versions, and exclusions.
- `skills/publication-trust/SKILL.md`: the trust levels. Not opened past the first 3,500 characters.

## Leave behind

- Templates that output finished methods paragraphs from a fixed frame. These produce uniform text and will read as machine output.
- Domain pipelines (ChIP-seq, ATAC-seq, Hi-C, and so on). Out of scope for prose.
- The AGPL-3.0 license. Copying any text from this repository into our MIT plugin would not be allowed, and this review copies none.

## Red flags

- `docs/security.md` says the tool sends data only to `encodeproject.org`. That is a stated policy, not a check I ran.
- Three Python lines match a network call pattern (`src/encode_connector/server/main.py`, `src/encode_connector/client/encode_client.py`). I did not open them.
- The README shows a clone-count badge that loads from a third-party gist. It is an image in the README, not code that runs.
- No instructions aimed at an AI reader found by the scan.

## Read

- `README.md` (first 3,000 characters)
- `skills/scientific-writing/SKILL.md` (first 4,500 characters)
- `skills/publication-trust/SKILL.md` (first 3,500 characters)
- A directory listing of `skills/`, `rules/`, and `agents/`

Not opened: the other skills, the Python source, `docs/security.md` in full, the tests.

Verdict: low
