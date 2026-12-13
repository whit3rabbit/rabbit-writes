# heshamfs/materials-simulation-skills

URL: https://github.com/heshamfs/materials-simulation-skills (upstream owner casing is HeshamFS)
Commit: 07f2909
License: Apache License 2.0 (LICENSE)
Category: Data Analysis & Statistics

## What it is

24 agent skills for numerical methods and materials simulation: stability checks, convergence studies, solver choice, SLURM scripts, post-processing, and ontology mapping. Each skill ships small Python scripts with `--json` output, and a deterministic eval gate that checks the documented numbers against the script output. It is mostly numerical code, not writing.

## Worth borrowing

- **Tri-state decisions where unknown is never a pass.** `scientific_explanations.py` renders a yes, no, or null verdict. Null means insufficient evidence. The README and the renderer both say a null is never a pass. For our `paper_check` findings, a "cannot tell" should not print as clean. Claim-evidence rows in `argument.md` already have a status, so this would mostly be a wording and exit-code rule. (`materials_simulation_skills/scientific_explanations.py`, `skills/GROUNDED_EXPLANATIONS.md`)
- **Critique the assertions, not only the output.** The grader reference says a passing grade on a weak assertion manufactures false confidence, and the grader must name assertions that a wrong output would also pass. Our `rabbit-rewrites` bench and `rabbit-reads` battery could add this step: for each check, ask what a wrong output would look like and whether the check would still pass. (`skills/meta/skill-evaluator/references/grader.md`, "Core principle" and step 7)
- **A tempting-shortcut table in the skill itself.** `post-processing/SKILL.md` ends its workflow with a table of shortcut, why it is wrong, and what to do. Each row is a false conclusion a model reaches by habit. Adapt this to `rabbit-papers` for the claim-strength mistakes the guardrails name, for example "two seeds agree, so the result is robust." (`skills/simulation-workflow/post-processing/SKILL.md`, "Common pitfalls & rationalizations")
- **Report the delta, and mark old numbers as old.** `EVALUATION_METHODOLOGY.md` puts the with-skill minus without-skill pass rate as the headline, and says a near-zero delta means the eval is too easy. It also marks its own 2026 uplift numbers as "not revalidated for the current versions" and tells readers not to cite them. We should copy the second habit for any number in `PROOF.md` that predates the current catalogue. (`docs/EVALUATION_METHODOLOGY.md`)
- **A validation scope file.** `VALIDATION_SCOPE.md` lists what a passing check does not establish, item by item, next to the checks that run. Our README and `PROOF.md` make similar claims in prose. A separate "not established" list is easier to audit. (`docs/VALIDATION_SCOPE.md`)

## Anti-slop we are missing

Nothing new. The repo has no prose-style checks, and its docs are short and direct. The scope and "not established" sections are a claims-discipline pattern, which guardrail 2 already covers.

## Scripts and resources

- `materials_simulation_skills/scientific_explanations.py`: the tri-state renderer. It takes trusted tool JSON on stdin and refuses model prose. One file, about 150 lines.
- `skills/meta/skill-evaluator/references/grader.md`: grader rubric with a no-partial-credit rule and a burden-of-proof rule. Short.
- `skills/simulation-workflow/post-processing/SKILL.md`: the pitfalls table and the verification checklist, as an example of a checklist tied to real output keys.

## Leave behind

- The "83 confirmed problems" audit and the "about 0.99 vs 0.64" uplift are the author's own historical numbers. The doc says they were not revalidated, so do not reuse them as evidence.
- Most of the measured delta comes from tool-invocation assertions, as the methodology doc admits. A check that the model ran a named script is not a check that the answer is right.
- The skill-evaluator adapters are built around many agent CLIs. We do not need that surface.
- `skills/meta/skill-evaluator/scripts/agent_adapters.py` lists install commands that pipe `curl` into `bash`. I saw these in a pattern scan of the file and did not open it. They are install hints, not run by the skill. Still, not something to copy.
- Numerical domain content, the ontology skills, and the HPC scripts do not transfer to prose.

## Red flags

None seen in the files I read. A scripted scan of the Python, skill, and doc files found `subprocess` calls (in the eval runner and skill utilities), `urllib` and `socket` use in the ontology OWL parser (it accepts only https and rejects insecure URLs), and no injection phrases, telemetry, or hidden text. The eval scripts pass credentials through environment variables for the agent CLIs they drive, which is expected for an eval harness. I did not open `skill_utils.py` or `eval_runner.py`.

## Read

- README.md
- skills/GROUNDED_EXPLANATIONS.md
- materials_simulation_skills/scientific_explanations.py
- docs/VALIDATION_SCOPE.md
- docs/EVALUATION_METHODOLOGY.md
- skills/meta/skill-evaluator/references/grader.md
- skills/simulation-workflow/post-processing/SKILL.md

Verdict: low
