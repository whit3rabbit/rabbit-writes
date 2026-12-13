# faust-donf/beamer-academic

URL: https://github.com/faust-donf/beamer-academic
Commit: 788e125
License: MIT (LICENSE file)
Category: Submission, Formatting & Conversion

## What it is

An agent skill that turns a thesis or paper (`.tex`, `.docx`, or `.pdf`) into a Beamer defense or conference deck. It runs an outline-then-content pipeline with human approval at each stage, uses a built-in theme with 13 page layouts, and compiles with xelatex. It targets Chinese defense slides.

## Worth borrowing

- **Figure provenance check.** The skill says never to use a full-page screenshot as a figure. After extraction, if the figure still shows paper text around it, the extraction is wrong and must be redone (`SKILL.md`, "Critical: Figure Extraction from PDF", step 4). Our `figures-tables.md` says to check the exported page, but nothing checks it. A cheap script check for a raster whose page is mostly text would catch the common failure. Source: `SKILL.md`.
- **Figure catalog before outline.** The agent lists every extracted figure with its source page and asks the author which ones must appear, and flags duplicates (`SKILL.md`, 1.2). We have no equivalent for a manuscript's figures. Small, useful.
- **Terminology table with first-use page.** `materials/terms.md` maps each English term to its Chinese rendering and the first page it appears on, so the same concept keeps one name (`SKILL.md`, 0.5). Our `argument.md` asks for one name per concept, but has no table for it, so the drift is caught only by a reader.
- **Offer choices, not open questions.** When feedback is vague, the skill offers two or three concrete options with the effect of each (`SKILL.md`, 5.1). This is a useful way to phrase `revise` mode questions in our skill, which currently asks open questions.

## Anti-slop we are missing

- **Uniform structure across slides.** The skill calls an identical layout on three pages in a row the sign of AI slides and bans it (`SKILL.md`, "Rhythm Constraints", and `references/writing-style.md`, "Rhythm Rule"). This is pattern 53 (excessive structure) moved to layouts. A script can detect three identical layout IDs in a row, but only if our tool ever reads slide source. Not on our current path.
- **Title and content red flags.** A list of stock Chinese phrases ("值得注意的是", "综上所述", "不难发现", "显而易见") and vague titles ("方法论", "实验部分") (`references/writing-style.md`, "Anti-AI Title & Content Check"). Our engine has no Chinese entries at all (I grepped `skills/rabbit-writes/scripts` for CJK characters and found none), so none of these phrases is covered. Adding Chinese support is a large decision, not a list edit. This repo is useful only if we take that on.

## Scripts and resources

- `scripts/extract_figures.py`: extracts figures from PDF, DOCX, and TeX. I read the header and the imports only. It calls `subprocess.run` for external extractors.
- `references/writing-style.md`: the red-flag list and six slide composition patterns. Worth reopening for the Chinese phrase list only. The composition patterns are slide-specific.

## Leave behind

- **Bullet ban as an anti-AI measure.** "`\begin{itemize}` is BANNED" is a rule about markup, not about prose. A slide with a plain paragraph can be just as machine-written. The rule would also reject a legitimate list. The skill's own pattern is to avoid lists, not to avoid machine phrasing. We should not copy the ban.
- **Character budgets as quality.** 150-200 characters per page and at most two equations is a layout rule, presented as style. It is useful for a talk, not a proof of quality.
- **Chinese-only phrase list.** The red flags are Chinese stock phrases and do not carry to English.
- **Instructions to fetch templates.** The skill tells the agent to search GitHub and Overleaf for a school template and "download and use" it. See Red flags.

## Red flags

- `SKILL.md`, step 0.3: "search for existing public beamer templates ... download and use." The agent is told to download and compile a `.sty` file from a search result without an approval step. A `.sty` is LaTeX code run during compilation. Under our rules, a download needs the user's explicit yes. The skill does not ask. This is the strongest concern in the repo.
- `SKILL.md`, step 0.2: the skill tells the agent to offer to run a TeX install through the user's package manager (roughly 3.5 GB on macOS). The user is asked, but the install is the agent's to run. Under our rules that is a system change needing the user's yes, and the offer should say what it installs.
- No injection text seen. No telemetry or network calls in `scripts/extract_figures.py`. I did not find any other outbound request in the files I grepped.

## Read

- `SKILL.md` (full)
- `references/writing-style.md` (full)
- `scripts/extract_figures.py` (header and imports, lines 1-25)
- Grepped across `scripts/`, `references/`, and `SKILL.md` for network and download calls

Not opened: `README.md` (13 KB), `references/layouts.md`, `references/tex-header.md`, `scripts/` beyond the header, `CHANGELOG.md`, `examples/`.

Verdict: low
