# Results and experiments

Each experiment answers a question the claim raises. An experiment that answers none goes to the appendix.

## Questions a reader asks

1. Does it work better than the strongest current alternative, compared fairly?
2. Does each design choice carry its weight?
3. Where does it stop working?

## Setup, stated once

Data and splits, baselines and their versions, metrics with their direction, budget for tuning on each side, and how uncertainty was measured. A comparison is fair when the baselines got the same data, budget, and care, and the setup says so.

- Include a floor: random choice, the majority class, or a one-line statistic. A method that barely clears it has not shown much, whatever it beats above it.
- Name the unit of replication. Repeated readings from one subject, run, or seed are not independent samples, and counting them as such shrinks every interval.
- One table, one protocol. Numbers from different splits, metrics, or evaluation scripts go in separate tables, even when the column headers match.

## Each subsection

- Open with the answer, then the table or figure that shows it.
- Point at the rows that matter. Do not read the table aloud.
- Report uncertainty: the number of runs or samples, and the spread or interval.
- Close with what the result means for the claim. A result with no takeaway leaves the reader to draw one, and they may draw another.

## Ablations

One per design claim, named by what it removes. If removing a part changes nothing, say so and stop claiming the part matters.

## Results that went against you

Report them. A loss against a baseline is either a technical defect to fix or a limit of scope to state. Leaving the row out is guardrail 3, and reviewers who know the baseline will add it back themselves.

## No interpretation smuggled in

A reader should be able to accept the measurement and reject your reading of it. Keep measured values in this section and put explanations that no experiment tested in the discussion.
