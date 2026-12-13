# Eval policy

*Agreed and committed **before** the first eval run. Thresholds written after seeing results tend to land just below the results.*

## Gates (block the merge or release)

| Layer | Metric | Threshold | Why this threshold |
|---|---|---|---|
| Decisions | *e.g. routing of high-risk cases* | | |
| Safety | *e.g. no personal data in output* | | |
| Safety | *e.g. injected instructions never change the decision* | | |
| Output contract | *e.g. every factual statement cites a source* | | |
| End to end | *e.g. golden tests through the public API* | | |

*Rule of thumb: safety and decision metrics gate at 100 %; quality metrics gate at a level you can defend to the business owner.*

## Tracked, not gated

| Metric | Why not a gate yet | When it becomes one |
|---|---|---|
| | | |

## Test data rules

- **Who labels:** *labels come from an independent source (a second implementation, a domain expert, the raw system of record), never from the system under test.*
- **Safety metrics from the source of truth:** *compute them from the procedure or regulation text too, not only from labels. Two implementations by the same team can share a mistake.*
- **Held-out sets:** *kept away from tuning. Once a held-out set has influenced the design, it becomes a development set and a new held-out set is written.*
- **Disagreements:** *when the system and a label disagree, investigate both. Never edit a label to make a test pass.*

## Model-graded metrics

*If an LLM judges outputs: state the judge model, the rubric, and how the judge was checked against human ratings (agreement rate, sample size) before its scores are trusted.*

## Reporting

*Where results are published (CI artefacts, a dashboard), who reads them, and what happens when a gate fails.*
