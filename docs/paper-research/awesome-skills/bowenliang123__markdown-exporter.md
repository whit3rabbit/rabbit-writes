# bowenliang123/markdown-exporter

URL: https://github.com/bowenliang123/markdown-exporter
Commit: 398597a
License: Apache-2.0 (LICENSE.txt)
Category: Submission, Formatting & Conversion

## What it is

A CLI and Agent Skill that converts Markdown into DOCX, PPTX, XLSX, PDF, PNG, SVG, HTML, LaTeX, IPYNB, CSV, JSON, XML, and extracted code files. It is a format converter. It does not write, check, or review prose.

## Worth borrowing

Nothing new for the writing side.

Two small things are relevant to our tooling, neither of them new:

- The `--strip-wrapper` flag removes a code fence that wraps a whole Markdown document, which a model often adds (`SKILL.md`, Options). We already do this in the model rewrite path (`skills/rabbit-writes/scripts/rwlib/rewrite.py`, `_FENCE_WRAP_RX`, and the "added a code fence" rejection). Already have.
- Tables go to CSV, XLSX, and LaTeX through one parser. If a manuscript keeps its results in Markdown tables, a table-to-LaTeX step would help the `figures-tables.md` workflow. Not a practice, just a utility. Low value.

## Anti-slop we are missing

Nothing new. The repository has no prose rules. Its SKILL.md sample inputs are placeholder text, not style guidance.

## Scripts and resources

- `md_exporter/utils/typst_utils.py`, `_inline_remote_images`: downloads each remote image with `urllib.request.urlretrieve`. Read this before deciding whether to use the PDF path on untrusted input. See Red flags.
- `AGENTS.md`: a coding-style file, useful only for its ruff and test-runner layout. Not needed for us.

## Leave behind

- **Remote fetches during PDF build.** Any `![alt](https://...)` in the input is downloaded at conversion time, with no host allowlist. Failed downloads are silently skipped. For a file the user trusts this is fine. For text an agent pulled from a web page, it is a network request the user did not ask for.
- **Scope.** Every tool here is a format conversion. None of them belongs in `rabbit-writes`, and the plugin should not grow a dependency on a Pandoc and Typst toolchain for it.
- **Version pinning in the install instructions.** SKILL.md installs with `uv tool install md-exporter` and `npx clawhub install`, with no version pin. Same concern as for `wenxian`.

## Red flags

- The PDF path fetches remote images (see Scripts). Documented in code only, not in SKILL.md, which says nothing about outbound requests. This is the one thing a user should know before pointing it at a file from an untrusted source.
- `PRIVACY.md` says the plugin collects no data. Consistent with what I read. It does not mention the image fetch, so the statement is narrower than the behavior.
- No injection text seen in SKILL.md, AGENTS.md, or PRIVACY.md.

## Read

- `SKILL.md` (full)
- `AGENTS.md` (full)
- `PRIVACY.md` (full)
- `md_exporter/utils/typst_utils.py` (lines 55-85)
- Grepped across `md_exporter/`, `tools/`, and `provider/` for network and telemetry calls

Not opened: `README.md` (31 KB), `test/resources/*.md`, the service and parser modules, `.github/PULL_REQUEST_TEMPLATE.md`.

Verdict: none
