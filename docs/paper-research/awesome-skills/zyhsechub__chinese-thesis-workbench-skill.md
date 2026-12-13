# zyhsechub/chinese-thesis-workbench-skill

URL: https://github.com/zyhsechub/chinese-thesis-workbench-skill
Commit: 1dac3f8
License: MIT
Category: Academic Writing & Drafting

## What it is

A workflow skill for Chinese undergraduate thesis and graduation-design papers. It runs a fixed 14-step pipeline: collect materials, resolve the school standard, extract project facts into an evidence folder, confirm an outline, draft from confirmed facts, produce figures and DOCX files, then run quality gates. Its best parts are the controls on evidence and figures. The AIGC style module is a small report-first helper, and it says plainly that it is not a detector.

## Worth borrowing

- Figure provenance table. Each figure or table has a row in a registry with `source_kind`, `source_path`, `image_path`, `evidence_source`, `first_mention`, and `status`. Source: `assets/thesis-ai-standard/templates/figure-registry.yaml` and `SKILL.md` (Quality Gates). Our `skills/rabbit-papers/references/figures-tables.md` plans figures by message and data need, but it does not record where each figure's data came from. A registry with `source_path` and a check that every referenced figure exists is cheap, and it catches a figure that nothing in the text points to.
- Source-type policy per figure. Architecture, flowchart, and ER diagrams must have an editable source. UI screenshots and test reports may be images. Source: the same YAML, `source_policy`. For papers, the equivalent rule is that a plot must be regenerable from a script and data file, and a diagram must be editable. Our `figures-tables.md` says "export vector formats" but says nothing about regenerability.
- Blocker classes. Each stop is one of `hard_blocker` (the affected part cannot continue), `limited_continue` (the rest can, but the affected claim stays provisional), or `user_choice_needed` (two valid sources conflict). Source: `references/workflow/stop-and-report.md`. Our `rabbit-papers` says "name each open `[MISSING: ...]`" but does not sort them. The three classes give the author a clear next step for each one.
- `needs_source` and `needs_evidence` lists in every rewrite output, next to "facts preserved". Source: `references/writing/aigc-style-governance.md`, Rewrite Output Format. Our `[MISSING: ...]` marker covers the gap, but the rewrite report does not list facts preserved. That list is a cheap audit of guardrail 1.
- Explicit boundary statement. The style helper says it "is not an AI detector and does not predict institutional AIGC scores." Source: `scripts/review/analyze_aigc_style.py`, module docstring. Our `skills/rabbit-writes/SKILL.md` does not mention detectors at all, so a user could take the scanner's output for a detector score. A sentence saying what the scanner is not would close that.

## Anti-slop we are missing

Nothing new in the sentence-level patterns. The Chinese cliché list (for example, "具有重要意义" and "前景广阔") is the Chinese counterpart of our promotional-language pattern and does not carry over.

One point that does carry over: "adjacent paragraphs with identical rhythm or sentence starts" (`aigc-style-governance.md`, risk patterns). Our `patterns.md` #52 covers rhythm inside a document. Checking the opening words of consecutive paragraphs is a narrower, scriptable test. The `sentence_start` helper in `analyze_aigc_style.py` extracts those openers, which is the input such a check needs.

## Scripts and resources

- `scripts/review/analyze_aigc_style.py`: a regex report over paragraphs, with labels per paragraph and a risk level. The pattern list is a small, readable example of a regex layer. Its patterns are Chinese, so the mechanism matters more than the list.
- `assets/thesis-ai-standard/templates/figure-registry.yaml`: the provenance template described above.
- `assets/thesis-ai-standard/templates/citation-crossref-register.yaml`: a register that ties each in-text citation to its verified source. Worth a look if we build a cross-reference check beyond `paper_check`'s key resolution.
- `references/workflow/stop-and-report.md`: the blocker classes.

## Leave behind

- The 14-step pipeline and the file-state model (`phase` and `status` values in a dashboard file). For a thesis with many moving parts it may help. For a plugin that runs one check at a time, it is heavy.
- The DOCX and Word-comment pipeline. Our skills write Markdown and LaTeX.
- The Playwright screenshot capture. It runs a browser on the user's machine and is not part of our scope.
- Title and filename rules for the output. Fine for a Chinese school, not for us.

## Red flags

None seen. The AIGC guidance and its YAML template both say the skill will not promise to bypass a detector, and I found no text that does. The one package dependency is Playwright (`package.json`), used only for screenshot capture. No hidden instructions or injection text seen in the files read.

## Read

- `SKILL.md` (lines 1 to 120)
- `references/writing/aigc-style-governance.md` (full)
- `references/workflow/stop-and-report.md` (grep for blocker classes, and lines 1 to 20)
- `assets/thesis-ai-standard/templates/figure-registry.yaml` (lines 1 to 30)
- `assets/thesis-ai-standard/templates/aigc-style-review.yaml` (lines 1 to 15)
- `scripts/review/analyze_aigc_style.py` (docstring, lines 1 to 25, and the function list)
- `package.json` (full)

Not read: `README.md`, `references/workflow/quality-gates.md`, `references/delivery/`, `references/standards/`, `scripts/docx/`, `scripts/literature/`, the rest of the YAML templates, and the `tests/` file.

Verdict: low
