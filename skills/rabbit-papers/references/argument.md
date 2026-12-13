# The argument

Settle this first.

## The claim

One sentence that says what the paper shows, under which conditions, and that could turn out false. A sentence no result could contradict is a topic, not a claim.

Then name the gap it closes. A **structural** gap means existing approaches cannot do the thing, whatever their tuning. A **quantitative** gap means they do it less well. A structural gap justifies a new design. A quantitative gap asks first for stronger experiments, and a paper that dresses one up as the other gets caught on the baselines.

## Claim and evidence map

One row per claim, including every claim the abstract and introduction make.

| Claim | Evidence | Strength | Status | Checked by, on |
|---|---|---|---|---|
| what the sentence asserts | table, figure, proof, or citation | from the ladder below | supported, weaker than stated, or missing | the person who opened the evidence, and the date |

A model can draft every column but the last. Only somebody who opened the table, log, or source fills it, and a row without it is still a draft.

A claim marked missing is cut, weakened, or turned into a named experiment that somebody still has to run before the sentence can go back in. Never fill the evidence cell from memory.

## Strength ladder

Pick the verb from the evidence, not from the ambition.

| Evidence | What the sentence may say |
|---|---|
| A proof, under stated assumptions | it holds, with the assumptions beside it |
| A controlled intervention, replicated | it causes |
| Held-out prediction across settings | it predicts |
| Correlation or a single comparison | it is associated with |
| One setting, one dataset, or a case | we observe, in that setting |

The ground truth caps the claim too. A result on real measurements may speak about the world, a result on a proxy speaks about the proxy, and a result in simulation speaks about the simulator. Name which one the sentence rests on.

Fix a weak claim with scope words inside the sentence itself, the ones that say on which data, under which assumptions, and at what scale it holds. Do not append a disclaimer. The strong sentence survives it, and somebody will quote that sentence alone.

## Novelty

A claim to be first rests on a search. Record where you searched, the query, and the date, and state the claim no wider than that search. Without a record, drop the word and describe what the work does.

## Consistency

- One name per concept, stage, and method, the same in the abstract, the figures, and the tables. A synonym reads as a second thing.
- Every number traces to a script, a log, or a cited source. A number nobody can trace comes out until somebody can.
- The abstract, introduction, results, and conclusion state one claim at one strength.

## Reverse outline

After a section is drafted, write one line per paragraph saying what it does. Read only those lines.

- A paragraph that takes two lines splits.
- A paragraph whose line supports no claim in the map comes out.
- Two adjacent lines that no connective can join mean a step is missing.
- A paragraph that could appear unchanged in another paper says nothing about this one.
