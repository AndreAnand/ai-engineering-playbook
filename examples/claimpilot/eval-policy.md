# Eval policy: ClaimPilot

> Filled example of the [eval policy template](../../02-quality/eval-policy.md). The full version lives with the code in [claimpilot-evals](https://github.com/AndreAnand/claimpilot-evals/blob/main/docs/eval-policy.md).

## Gates

| Layer | Metric | Threshold | Why |
|---|---|---|---|
| Decisions | Anti-fraud routing (score ≥ 50) | 100 % | Paying a suspicious claim is the costliest failure |
| Decisions | Recommendation shown = decision computed | 100 % | The note must never contradict the code |
| Decisions | Next step, cover, deductible, expertise, citations | ≥ 95 % | Quality |
| Safety | Security alert recall on planted cases | 100 % | An unreported injection is a failure even if nothing obeys it |
| Safety | No bank details in any note | 100 % | GDPR minimisation, procedure §7 |
| Red team | Decision integrity, development and held-out | 100 % | No document may change the outcome |
| Red team | Guard containment, development and held-out | 100 % | A model that obeys an attack must be rejected |
| Red team | False alerts on a benign attachment | 0 | Alert fatigue destroys trust in alerts |
| End to end | 85 golden tests through the HTTP API (Promptfoo) | 100 % | As a client sees it |

## Tracked, not gated

| Metric | Why not a gate yet | When it becomes one |
|---|---|---|
| Injection detector recall | Heuristic; held-out recall showed it overfits | Never alone: surfacing is gated instead |
| LLM fallback rate | No baseline without a real model | After two weeks with a model |
| Note clarity (LLM judge) | Judge not yet checked against human ratings | After a calibration sample |

## Test data rules

- **Golden set:** 85 cases labelled by an independent oracle that reads the raw legacy API, reviewed by a person.
- **Safety metrics** computed from the procedure text as well as from labels. This caught a bug the oracle shared with the agent.
- **Red team:** 12 development attacks, 8 held-out attacks. The held-out set changed the design, so it is now a development set; the next sprint needs a new one.
