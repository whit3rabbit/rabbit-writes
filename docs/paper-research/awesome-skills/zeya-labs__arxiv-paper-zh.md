# zeya-labs/arxiv-paper-zh

URL: https://github.com/zeya-labs/arxiv-paper-zh
Commit: ac0b1e6
License: MIT
Category: Reading, Summarization & Q&A

## What it is

A skill that downloads an arXiv paper's LaTeX source and PDF, keeps the English and Chinese source trees apart, has the agent translate the Chinese copy by hand with a glossary, and compiles `paper-zh.pdf` with `tectonic`. A helper script scans the translated TeX for English prose that was left behind.

## Worth borrowing

- Freeze the original and translate a copy. The skill never edits `source/` while it writes `source-zh/`, and its verify step confirms the original is unchanged. Our `rabbit-papers` revise mode already asks for a copy outside the paper's directory, so this is a check, not a new idea. Source: `arxiv-paper-zh/SKILL.md`, Steps 3 and 7.
- Scan the finished copy for text that should have changed and did not. The scanner (`inspect_tex.py scan --scope full`) looks for leftover English prose in the Chinese tree. Our engine looks for machine-writing patterns, so the reverse check is missing. Source: `arxiv-paper-zh/SKILL.md`, Step 5.
- Keep a short term table that grows during the work. Each new term choice goes into `translation/glossary.md` at the moment it is made. Our `argument.md` asks for one name per concept, but it has no file that records the choices. Source: `SKILL.md`, Step 2 and "Translation Conventions".
- Compile the result before calling it done. A translated paper that does not build is not finished. Our `rabbit-papers` checker reads LaTeX without building it. Source: `SKILL.md`, Step 6.

Chinese-only: the translation conventions and the CJK font setup. Carries over: freezing the original, the scan for leftover prose, and the compile check.

## Anti-slop we are missing

Nothing new. The repository is about translation fidelity, not writing style.

## Scripts and resources

- `arxiv-paper-zh/scripts/inspect_tex.py`: the leftover-prose scanner. Not read in full, only searched.
- `arxiv-paper-zh/scripts/build_translated_paper.py`: the build wrapper. Not read in full, only searched.
- `arxiv-paper-zh/references/troubleshooting.md`: build problems and CJK font fixes (1.8 KB). Not opened.

## Leave behind

- The skill targets Chinese only. Its conventions (`新视角`, `前馈式`) are fixed in the file. Nothing carries over to English.
- The skill insists on manual translation and bans machine translation APIs. That is a choice of the author, and it costs time on every paper.
- It recommends Linux. The plugin's owner works on macOS, so the Linux-first advice would need changing.

## Red flags

- `arxiv-paper-zh/SKILL.md`, Step 6, tells the agent to download `https://drop-sh.fullyjustified.net` with `curl`, save it, and run it with `sh`. The same download and run happens automatically in `scripts/build_translated_paper.py` (around lines 52 to 90, found by search) unless `--no-install-tectonic` is passed. A remote shell script runs with no pinned version or checksum. The SKILL calls this the "official installer." I did not verify that claim. Downloading and running an installer from a host we have not verified is the pattern we should not copy.
- The SKILL tells the agent not to stop and ask the user when `tectonic` is missing, and to install it instead. That removes a confirmation step before a download and an install.
- The fetch script downloads arXiv sources and PDFs. That is the expected use.

## Read

- `arxiv-paper-zh/SKILL.md` (full)
- `.github/workflows/validate.yml` (full, short)
- `README.md` and the scripts were searched, not read in full. The two scripts were searched with `st` for subprocess, curl, and install calls, and the installer lines were checked.

Verdict: low
