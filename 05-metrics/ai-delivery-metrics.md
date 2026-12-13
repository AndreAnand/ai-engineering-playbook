# AI delivery metrics

*What to report to leadership each month. Four groups, few numbers each. Every number has a trend and a one-line explanation; a number nobody acts on should be dropped.*

## 1. Value

| Metric | Definition |
|---|---|
| Time saved per task | Time for the task before vs with the system, measured on a sample |
| Adoption | Share of eligible tasks where the system was used |
| Acceptance | Share of outputs used without major edits |

## 2. Quality and safety

| Metric | Definition |
|---|---|
| Eval gates | Gates passing / total, per release |
| Decision accuracy | On the golden set and on a weekly production sample reviewed by a domain expert |
| Safety incidents | Count and severity, with links to postmortems |
| Guard rejection rate | Share of model drafts rejected by output checks |
| Fallback rate | Share of tasks served by the non-model fallback |

## 3. Cost and performance

| Metric | Definition |
|---|---|
| Cost per task | Model + infrastructure cost / tasks |
| Latency | p50 and p95 per task |
| Availability | Share of time the system answered within the agreed latency |

## 4. Delivery

| Metric | Definition |
|---|---|
| Lead time | From idea agreed to live for users |
| Change failure rate | Releases that needed a rollback or a fix |
| Open risks | Count of risks scored 6 or 9 in the register |

## Report format

1. **Headline:** one sentence on whether the system is creating value safely.
2. **Numbers:** the four tables, with last month's values beside this month's.
3. **What changed and why:** releases, incidents, findings.
4. **Decisions needed:** what leadership must decide, with a recommendation.
