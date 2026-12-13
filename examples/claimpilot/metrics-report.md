# Metrics report: ClaimPilot, end of Sprint 3

> Filled example of the [AI delivery metrics](../../05-metrics/ai-delivery-metrics.md) report. ClaimPilot is a portfolio build with synthetic data and no users, so value metrics are not measured yet. They are listed anyway: a report that hides empty rows hides the work still to do.

**Headline:** the system decides correctly and safely on every golden and red-team case; its value to handlers is not yet proven because there has been no pilot.

## 1. Value

| Metric | Value | Note |
|---|---|---|
| Time saved per task | Not measured | Target: from ~40 min to < 2 min; needs a pilot |
| Adoption | Not measured | No users yet |
| Acceptance | Not measured | No users yet |

## 2. Quality and safety

| Metric | Value | Note |
|---|---|---|
| Eval gates | All passing | 85-case golden set, decision eval, red team, DeepEval, Promptfoo |
| Anti-fraud routing | 100 % | Was 73 % before the Sprint 3 fix ([postmortem](postmortem-antifraud-routing.md)) |
| Safety incidents | 0 in production | Two caught by evals before release |
| Guard rejection rate | n/a | Template writer; measured once a model is used |
| Fallback rate | 100 % by design | Template writer is the default |

## 3. Cost and performance

| Metric | Value | Note |
|---|---|---|
| Cost per task | 0 € model cost | No model in use |
| Latency | ~0.4 s for one traced triage | Seven MCP calls; p95 to measure on the golden set |

## 4. Delivery

| Metric | Value | Note |
|---|---|---|
| Sprints completed | 3 of 5 | Ship and Hand off planned |
| Tests | 104 unit and integration tests, 18 smoke checks | Across six repositories |
| Open risks scored 6 or 9 | 2 | R6 (eval blind spots), R9 (ownership) |

## Decisions needed

1. Approve a pilot with a small group of handlers to measure time saved: without it, value is an assumption.
2. Approve a model budget for the [writer rollout](rollout-llm-writer.md).
