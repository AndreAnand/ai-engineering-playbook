# Risk register

*Started at kick-off, reviewed at every sprint review. A risk without an owner and a next action is a worry, not a managed risk.*

## Scoring

- **Likelihood** and **impact**: 1 (low) to 3 (high). **Score** = likelihood × impact.
- Score 6 or 9: discussed at every sprint review and reported upward.
- Close a risk only with evidence (a test, a metric, a signed review), and keep the closed row.

## Register

| ID | Risk | Category | L | I | Score | Mitigation | Evidence it works | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|
| R1 | | | | | | | | | Open |

## Categories worth checking for any AI system

- **Decision quality:** the system recommends the wrong action, and the error looks plausible.
- **Prompt injection:** content the system reads changes what it does.
- **Data exposure:** personal or confidential data reaches a model, a log or a user who shouldn't see it.
- **Dependency:** a model, provider or price changes under you.
- **Evaluation blind spots:** the evals share the system's mistakes, or were tuned on the test data.
- **Adoption:** users don't trust the output, or trust it too much.
- **Ownership:** nobody on the customer side can run or change it after hand-off.
- **Cost:** cost per transaction grows faster than value.
