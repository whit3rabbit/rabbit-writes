# SiyaoZheng/GEZHI

URL: https://github.com/SiyaoZheng/GEZHI
Commit: f0dc2da
License: MIT (LICENSE, copyright 2026 Siyao Zheng)
Category: Data Analysis & Statistics

## What it is

A Python control plane (`gezhi`) for agent-driven empirical social-science papers. It runs a loop: one review pass judges the whole paper, then one bounded revision pass edits only authorized source files and rebuilds the artifact. The repo also has an economics writing checklist (IZA DP 16276, in Chinese) turned into 302 pass/fail tests, and an example script that runs an external checklist reviewer on a PDF snapshot.

## Worth borrowing

- **Tag each check by how it can be verified.** The checklist marks every item as (M) machine-checkable, (H) the author judges it, or (R) needs a real reader to test it. Our `paper_check` already splits mechanical from reading findings in audit mode, but the tag is per finding, so a reader knows what kind of evidence closes it. A three-letter tag in the `rabbit-papers` finding format is cheap. (`examples/scientificity/docs/dp16276-tdd-checklist.md`, header)
- **Keep only checks the artifact can decide.** The v1.2 changelog in that checklist deletes 20 items that cannot be decided pass or fail from the manuscript, such as "the abstract was written after the results" (paraphrased from the Chinese). This is a rule about the test suite, not the paper. Our `review.md` asks a reviewer for judgments that often cannot be settled from the text. Drop those, or move them to a separate list. (same file, version record)
- **Red, green, refactor for revision.** The checklist says run the suite first and list every FAIL, change the text only to turn a FAIL to PASS, then polish with all PASS held. Our `revise` mode already keeps a copy and runs `--against`. Adding "list the failing checks before editing" to that mode gives the same order without new tooling. (same file, header)
- **One root diagnosis before the findings.** The README says the review pass should "diagnose one root problem, not a pile of surface symptoms." Our `audit` mode orders findings by what would sink the paper, which is close. A single named root cause at the top of the audit would make the ordering explicit. (`README.md`, "格 · judge the whole")
- **Fresh snapshot, immutable run output.** The example script says each run is a fresh snapshot: it extracts the current PDF, sends only that snapshot to the reviewer, and writes run artifacts that are never overwritten. Our review mode already starts a fresh subagent. Writing each run's output to its own directory would make two runs comparable. (`examples/scientificity/scripts/ai4ss_autochecklist_review.py`, module docstring)

## Anti-slop we are missing

Nothing new as a pattern. The intro checks (hook types, a central question by the third paragraph, the punchline in the first few paragraphs) are close to our `introduction.md` rules but are economics-specific. Our reverse-outline check already covers "a paragraph that could appear unchanged in another paper." A script could check the position rules (question by paragraph three) cheaply. A model reading is needed for whether a hook is an "interesting puzzle."

## Scripts and resources

- `examples/scientificity/docs/dp16276-tdd-checklist.md`: the 302-item checklist, tagged M, H, and R. Read the header and Suite 1 to 4. The rest uses the same format.
- `examples/scientificity/scripts/ai4ss_autochecklist_review.py`: the snapshot-and-immutable-output pattern. I read the docstring and imports only.

## Carry-over note

The checklist text is Chinese. Ideas that carry to English: the M, H, and R tag, the red-green-refactor order, and the rule to keep only artifact-decidable checks. Economics-only and not for us: the 18 topic strategies, the "golden ticket" paragraph, the five-pillar intro, and the named economists and papers used as examples.

## Leave behind

- The orchestration (`gezhi` control plane, leases, supervisors, heartbeat scheduler) is far larger than a writing skill needs. Only the review and revise split is worth keeping.
- The example review runs on a third-party model service (DeepSeek) and sends the manuscript snapshot there. That is a data flow our plugin does not have and should not add.
- The repo's own `llms.txt` and default API setup route work to a named third-party provider. Not for us.
- The GEZHI README calls the design "scholar-centered," and the claim of "keeping the researcher at the architecture layer" is a design statement, not evidence. No accuracy measure is shown in the files I read.

## Red flags

- `llms.txt` is written for a coding agent. It tells the agent to install the package from a git URL, to read API keys from environment variables and `~/.config/gezhi/api.env`, to configure the project's research loop, and to not run a heartbeat until checks pass. The instructions are scoped to the repo's own setup, but they tell an agent to use credentials and to start a scheduled job. Under the brief, I note that and carry on.
- `.claude/homunculus/instincts/inherited/gezhi-instincts.yaml` is a set of auto-generated "instincts" (behavior rules with confidence scores) written into the repo as agent-loaded context. It is generated from one commit and one repo analysis, and the file says it supplements existing rules. Those rules affect agent behavior, so a repo-level file of that kind deserves review before anyone loads it. The `.claude/identity.json` and `.claude/ecc-tools.json` files are generated by the same tool.
- No hidden text or injection phrases found in the files I read.

## Read

- README.md
- llms.txt (first 3,000 characters)
- .codex/AGENTS.md
- .claude/research/gezhi-research-playbook.md
- .claude/skills/gezhi/SKILL.md
- .claude/homunculus/instincts/inherited/gezhi-instincts.yaml (first 2,500 characters)
- .claude/identity.json, .claude/ecc-tools.json (first 800 characters)
- examples/scientificity/docs/dp16276-tdd-checklist.md (first 110 lines)
- examples/scientificity/scripts/ai4ss_autochecklist_review.py (first 40 lines)

Not read: `skills/gezhi-project-setup/SKILL.md` (570 lines, the runbook), `skills/gezhi-template-author/SKILL.md`, the Python source under `src/gezhi/`, and the rest of the checklist.

Verdict: low
