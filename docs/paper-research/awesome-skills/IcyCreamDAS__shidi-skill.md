# IcyCreamDAS/shidi-skill
URL: https://github.com/IcyCreamDAS/shidi-skill
Commit: b3f66f2
License: MIT
Category: Autonomous Research Systems

## What it is
A Claude Code skill called "shidi" (a junior labmate persona) for materials and chemistry research. It runs literature surveys, scores papers on seven dimensions, reads papers in full or by abstract, drafts experiment plans, and makes figures. The skill files are in Chinese, with a Pro and a Flash mode. The reference scripts are in Python and use only the standard library.

Carries over to English: the citation check, the scoring script split, and the report lint. Works only in Chinese: the persona, the GB/T 7714 default style, and the journal lists.

## Worth borrowing
- Citation check by DOI, in two registries. `verify_refs.py` asks Crossref first. If Crossref has no record, it asks doi.org with a HEAD request and does not follow redirects. A 302 means the DOI is registered. A 404 means it is probably fabricated. A network failure returns "unverified," never "fabricated." Our `--lookup` already keeps unknown as unknown. The redirect trick is new. Source: `skills/shidi/scripts/verify_refs.py`, `verify_dois`.
- Retraction check on each record. The script reads Crossref's update fields and subtype, and also the title prefix, and flags a paper as retracted. The list in `ours.md` shows no retraction check. A cited retracted paper is a serious defect in a manuscript. Source: same file.
- Three-field match on each reference: title, journal, and year, compared with the registry record. A mismatch becomes "to verify," not a silent pass. Check whether our lookup compares all three before adding this. Source: `skills/shidi/references/citation-verify.md`.
- A citation rule about provenance. Every cited paper must come from a URL or PDF the task actually fetched. A paper the model "remembers" gets fetched first or dropped. We have "cite only what somebody has read," but this version names the ledger the author can check. Source: `skills/shidi/modes/pro/SKILL.md`, step 5.
- A year-spread check on a reference list. If a field has well-known foundational papers and the list has none, the search missed the classic work, so run one more search. This is scriptable as a histogram of years. Source: same file.
- Data that loses its conditions is marked "insufficient," not copied. Each extracted number needs its test standard, sample size, and error type. A value without them is flagged rather than copied as a bare figure. Source: `skills/shidi/references/paper-card.md`, section 05. This is the best idea in the repository for `rabbit-reads`.
- Scores are computed by a script, and the model supplies only integer sub-scores. The script applies caps, a veto, and the total. We have no scoring, so this is a design note, not a gap. Nothing new.

## Anti-slop we are missing
- Process narration in a deliverable. A line such as "DOIs were verified against CrossRef" or "no retraction found" describes the work rather than the paper. The repository's report lint catches a short list of these with one regex. Made-up example: "All DOIs were checked against Crossref and none were retracted." Scriptable: yes. Source: `skills/shidi/scripts/verify_refs.py`, `style_pass`, the PROCNOTE code. The list in `ours.md` does not name this form.
- A DOI link whose literal parentheses break the Markdown link. The fix is to percent-encode the parentheses. Made-up example: `[link](https://doi.org/10.1000/a(b))`. Scriptable: yes. Source: `verify_refs.py`, PARENDOI. This is a formatting defect, not a voice issue, and it belongs in the citation check.
- Headings that read as sentences. The lint flags two or more level-two headings over eight words, and a long list of top-level sections with no subsections. Scriptable: yes. Source: `verify_refs.py`, LONGHEAD and FLATSTRUCT. Our title-case check (item 57) does not measure length.

## Scripts and resources
- `skills/shidi/scripts/verify_refs.py`: DOI check, retraction flag, and the report lint. Stdlib only. Worth opening again. Its `style_pass` function is short and has a comment on why it uses no model.
- `skills/shidi/references/citation-verify.md`: the rules in short form, including the "never invent a DOI" red line.
- `skills/shidi/references/figure-guidelines.md`: a short list of figure rules. The "say whether error bars are SEM or SD and give n" rule is already in our figures file.

## Leave behind
- A persona that flatters the user when corrected ("师兄这一下就点到我的死穴了"). We reject sycophantic tone (item 2). The skill states the rule as a feature.
- Scoring papers by journal, network, and "who the author knows." The network dimension rewards names, and the skill's own text tries to stop that.
- The fallback to a Sci-Hub search when a paper is paywalled. The skill says it only hints, but the hint points at a pirate site.
- The long list of Chinese journals and their impact factor bands. Specific to one market, and I did not check whether it is current.
- "Honest" framing and similar openers. Already in our catalog as narrated candor.

## Red flags
- The paywall fallback suggests a pirate site. Not run by the code, but the skill text includes it.
- The PDF fetcher calls OpenAlex and Unpaywall, per the pro SKILL. I did not open `fetch_pdfs.py` or run it. The network calls in `verify_refs.py` go to api.crossref.org and doi.org only.
- No injection text seen. The skill explicitly says the model does not write the style lint's rewrite suggestions, because that would be an injection channel. That matches our design.

## Read
- `skills/shidi/SKILL.md`
- `skills/shidi/modes/pro/SKILL.md` (first 140 lines)
- `skills/shidi/references/citation-verify.md`
- `skills/shidi/references/figure-guidelines.md`
- `skills/shidi/references/paper-card.md`
- `skills/shidi/references/scoring-system.md` (first 60 lines)
- `skills/shidi/scripts/verify_refs.py` (all, in two reads)

Not read: the flash mode files (their sizes match the pro copies, but I did not open them), the tests, the examples, the Chinese README.

Verdict: medium
