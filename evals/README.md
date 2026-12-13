# Trigger evals

Near-miss prompts for the seven skills. Each case reads like a job for one skill and belongs to another, or to none, and its graders check which `Skill` call the run made.

```bash
claude plugin eval . --tag trigger --ablation none
```

`--ablation none` matters. Under the default with-and-without run, a `tool_used: Skill` grader is reported but left out of the score, and these cases have nothing else to score.

A run is a real model session on your own credential: nine cases at three runs each. Nothing in CI runs it. `check_trigger_evals` in `scripts/validate.py` checks only that each case names real skills and that every skill has a case where it should load.

Each `case.yaml` is written as JSON, which is valid YAML, so `validate.py` can read it with the standard library.
