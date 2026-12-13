# calix-l/awesome-latex-skills

URL: https://github.com/calix-l/awesome-latex-skills
Commit: 7c29d3c
License: MIT
Category: Academic Writing & Drafting

## What it is

Five skills for LaTeX manuscripts: `latex-rescue` (fix build errors), `latex-polish` (edit prose without changing claims), `latex-fmt` (move a paper to a venue template), `paper-read` (map claims to evidence), and `pdf2tex` (rebuild editable LaTeX from a PDF). A Python CLI (`als`) installs the bundles and runs build, verification, and evaluation helpers. Version 1.25.0.

## Worth borrowing

- A LaTeX command to package map. When a build reports `Undefined control sequence \cref`, the fix is `cleveref`. A table of common commands (`\subcaption`, `\si`, `\multirow`, `\cellcolor`) and environments maps to their packages. Script can check the preamble of `paper_check` input for `\cref` without `cleveref`, or `\subcaption` without `subcaption`. Deterministic. Source: `latex-rescue/references/error-catalog.md`, "Package to Command Mapping" and "Environment to Package Mapping".
- A small LaTeX typo table with safe auto-fixes (`\usepacakge` to `\usepackage`, `\capton` to `\caption`, `\seciton` to `\section`). Only the exact-match misspellings belong in a fixer, and nothing else. Source: `latex-rescue/references/error-catalog.md`, "Typo Corrections".
- Four verdicts for each claim during paper reading: supported in the inspected setting, partially supported, not established by the inspected material, cannot assess with available evidence. Their point is that missing evidence and contrary evidence are different findings. Our `rabbit-papers` audit reports findings but does not name this split. Source: `paper-read/references/critical-appraisal.md`, first section.
- A claim-type table. Each kind of claim (empirical gain, efficiency, generalization, theorem, dataset, survey) names what to check and what the conclusion may cover. An efficiency claim without hardware, precision, and batch size is hard to transfer. Source: `paper-read/references/critical-appraisal.md`, "Match evidence to the claim".
- Percentage versus points. `3.2%` gain and `3.2 percentage points` are different claims. A regex can flag an improvement verb followed by a percent sign and no `relative` or `points` qualifier. Source: `latex-polish/references/style-guardrails.md`, "Numbers and units". Our engine does not check this, as far as I can find in `lexicon.json` and `patterns.md`.
- Keep failed and missing runs in the evaluation report. They say the repeated-trial runner "retains every failure or missing run" and prepares blind tasks by default. Our `rabbit-rewrites` bench should do the same. Source: `README.md`, "One interface" section, and `evaluation/README.md`.

## Anti-slop we are missing

- A non-native-English lint pack, gated behind an explicit flag and never inferred from the author. Examples that a regex can catch: `different with`, `depends from`, `based from`, `consist with`, `comparing with`, `we firstly`, `make experiments`. Source: `latex-polish/references/chinglish-patterns.md`. Only add this if we want an ESL mode. The file warns against guessing the author's language background, and so should we.
- Sentence openers "Based on the observation that..." where the real relation is method. A regex finds the opener. Only a model can tell whether "Based on" marks a foundation or a method. Source: `latex-polish/references/chinglish-patterns.md`, section 17.
- "Most of methods" with no article, and "In the nature" or "the research on NLP." Script can catch some forms. Source: `latex-polish/references/chinglish-patterns.md`, sections 10 and 18. Same ESL caveat.

## Scripts and resources

- `latex-rescue/references/error-catalog.md`: the error-to-fix table. Worth a read when `paper_check` starts running a build.
- `latex-rescue/scripts/check_build.py` (not opened): a fresh-build helper that keeps per-pass logs and a build report. Read it before any build work. I did not open it.
- `latex-polish/references/style-guardrails.md`: the "preserve the metric, the conditions, and the modality" rules. Mostly covered by our guardrail 2, but the numbers section is new to us.

## Leave behind

- The scale is far beyond what a prose and paper checker needs. Lockfiles, receipts, SHA-256 adoption, an exclusive installer lock, and a release verifier all serve a five-skill bundle. Our `install_host.py` already records what it wrote. Keep ours.
- The `latex-polish` guardrails say the skill "does not silently turn a relative percentage into percentage points." That is right. The surrounding material is long and mostly generic instruction to a model.
- The Chinglish file frames English errors by author background. Our voice-first design is better. Do not import the framing.
- Many reference files are long lists of instructions with no test that a model follows them. The repository reports a 12-run pilot and says "No measured quality gain is claimed." That is honest, and I did not verify any of the test machinery.

## Red flags

None seen in the files I read. The README says ordinary installs never replace differing content, and updates stop when a bundle has local edits. I did not read the installer or the CLI scripts, so I cannot confirm those claims or say whether any script makes a network call.

## Read

- README.md
- latex-polish/SKILL.md
- latex-polish/references/style-guardrails.md
- latex-polish/references/chinglish-patterns.md
- paper-read/references/critical-appraisal.md
- latex-rescue/references/error-catalog.md
- evaluation/README.md

Verdict: medium
