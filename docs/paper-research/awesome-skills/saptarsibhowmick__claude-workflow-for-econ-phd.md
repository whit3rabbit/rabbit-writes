# saptarsibhowmick/claude-workflow-for-econ-phd
URL: https://github.com/saptarsibhowmick/claude-workflow-for-econ-phd
Commit: a333a6f
License: MIT
Category: Autonomous Research Systems

## What it is
A Claude Code scaffold for a multi-paper economics dissertation. It has a file-safety regime (deprecate and replace, never delete), 11 agents including writer, editor, and two referee personas with critics, a literature note pipeline that reads Zotero PDFs in chunks, and an audit protocol run in a fresh session. The README credits four upstream projects. The writing-related files are `.claude/agents/`, `.claude/rules/quality.md`, `.claude/rules/literature-notes.md`, and `.claude/skills/referee2` and `blindspot`.

## Worth borrowing
- A "what would change my mind" line on every major referee comment. The methods referee agent requires it. Our review mode asks for an objection and a severity, but not the evidence that would settle it. This is the most useful single add. Source: `.claude/agents/methods-referee.md`.
- A third class for referee points: TASTE, beside FATAL and ADDRESSABLE. A point the author may decline without changing the design goes in TASTE, so it does not count as a defect. Our review has sinks, weakens, and polish, which grade effect, not whether the author has to act. Source: `.claude/agents/editor.md`, step 5.
- A "blindspot" grid for results. It crosses problems and opportunities with what is present in the output and what is absent. The absent-and-problematic cell is checks never run, such as placebo tests. The present-and-opportunity cell is richness ignored, such as a heterogeneity pattern in an appendix table nobody discusses. Our review checks other explanations and limits, but not the opportunities left unused. Source: `.claude/skills/blindspot/SKILL.md`.
- Design-specific completeness. A difference-in-differences paper must discuss parallel trends. An IV paper must say which local effect it estimates. An RDD paper must show a manipulation test and bandwidth sensitivity. Our cs-ml pack covers machine learning venues only. An economics pack would use this list. Source: `.claude/agents/writer-critic.md`, check 4, and `.claude/skills/referee2/SKILL.md`, audit 5.
- A notation registry checked against each section. The writer reads it first, and the critic flags drift. Our method section says to define each symbol once, but nothing checks it against a file. Scriptable in part, since a registry lists macros and symbols. Source: `.claude/agents/writer-critic.md`, check 6.
- Results narration in economic units. The critic requires effect sizes in plain terms, not only the significance star. Check whether our evaluation reference covers magnitude. The `ours.md` list does not name it. Source: `.claude/agents/writer-critic.md`, check 5.
- Empirical notes that reproduce the estimate with its table and column. Its literature-notes rule asks for the coefficient, its standard error, and where in the paper it sits, and it says to write "not reported in the paper" instead of guessing. This is a rule for `rabbit-reads`. Source: `.claude/rules/literature-notes.md`, equations and specificity.
- Reading a PDF in four-page chunks, in batches of three, with running notes written after each batch. The stated reason is to stop skimming and to catch errors before the next batch builds on them. Check whether `rabbit-reads` already chunks its reading. Source: `.claude/rules/literature-notes.md`, PDF splitting.

## Anti-slop we are missing
Nothing new in the sentence-level list. The writer's humanizer pass names "it is worth noting," "importantly," "this suggests that," and "in conclusion," and our lexicon and transition patterns cover them. The claim-elaboration-hedge shape is item 41 in our catalog.

## Scripts and resources
- `.claude/skills/referee2/SKILL.md`: the five-audit list (code, cross-language replication, directory, output automation, econometrics). The replication tolerances are concrete: point estimates to six decimals, standard errors to four, p-values to three. Our cross-language rule has no tolerance. Worth reading again for that line.
- `.claude/skills/blindspot/SKILL.md`: the four-quadrant grid and the report format.

## Leave behind
- The quality score with point deductions (80 commit, 90 push, 95 submission). It turns a referee judgment into a number. We chose no score on purpose.
- The "fresh terminal" rule as a hard requirement. It is a sound idea, but the skill cannot check that a session is fresh. We already use a fresh subagent, which is the same idea with a check we can make.
- The PreCompact hook. It writes a file that says only "Context Snapshot (Pre-Compaction)" and a fixed sentence telling Claude to read it. It holds no state. The SessionStart hook then lists that stub as the latest snapshot, so a restored session gets no information.
- The rule that outputs are never edited in place, with deprecated copies kept beside them. It suits data work. For prose it makes every draft a new file.
- The writer agent's rule to expand each paragraph into a fixed move list. It sets a template for argument shape that our paragraph-job list already covers in a looser form.

## Red flags
- No injection text seen in the files I read.
- The settings file allows `python3 *`, `Rscript *`, and `stata *` without prompts. Acceptable for a research machine, but it is a broad grant.
- The PreToolUse hook blocks writes to any path containing `bibliography.bib` or `settings.json`. No comment in the repository explains why, so a reader has to infer the reason before copying it.
- I saw no network calls in the files I read. The README tells the user to fork a GitHub repository, as a setup step.

## Read
- `README.md` (first 70 lines)
- `CLAUDE.md`
- `.claude/agents/writer.md`
- `.claude/agents/writer-critic.md`
- `.claude/agents/editor.md`
- `.claude/agents/methods-referee.md`
- `.claude/rules/quality.md`
- `.claude/rules/literature-notes.md`
- `.claude/skills/referee2/SKILL.md`
- `.claude/skills/blindspot/SKILL.md`
- `.claude/settings.json`

Not read: the other agents, the other rules, the other skills, the paper template, the dissertation files.

Verdict: medium
