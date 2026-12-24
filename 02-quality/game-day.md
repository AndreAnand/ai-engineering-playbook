# Game day

*A game day breaks one dependency on purpose, under realistic use, and checks a hypothesis written beforehand. It finds what tests cannot: how the running system behaves when something it relies on fails. Script it, so it runs in CI and not just once.*

## Choosing the fault

*Start with the dependency that is most likely to fail in production and most damaging when it does. For an AI system that is usually the model provider or gateway: outage, rate limit, expired key, slow responses.*

*Test "dead" and "hung" separately. A dead dependency fails in milliseconds; a hung one holds the user for as long as your timeouts and retries allow. Then test the data sources: a missing answer must never be read as a safe one (no fraud score is not a low fraud score).*

| Fault | Why now | How to inject it |
|---|---|---|
| | | *e.g. stop the container, scale to 0, replace with a pod that never answers* |

## Hypothesis

*One paragraph, written before the run, that a check can prove false. Include what users still get, what they lose, and a time limit.*

> When ___ is unavailable, every ___ still ___, with ___, within ___. When it comes back, ___ resumes without ___.

## Method

| Phase | State of the dependency | Expected behaviour |
|---|---|---|
| 1. Baseline | Healthy | |
| 2. Fault | Broken | |
| 3. Recovery | Restored | |

*Run the same inputs in every phase, so results can be compared case by case.*

## Checks

| Check | Threshold |
|---|---|
| Availability: every request answered, with a result or a clear error | 100 % |
| Correctness: decisions identical to the baseline, when the fault doesn't touch the data they need | 100 % |
| Missing data stops or escalates the decision, never defaults to the safe-looking answer | 100 % |
| The degradation is visible (reason given to the user or in logs) | 100 % |
| Latency during the fault, retries included | *e.g. p95 ≤ 5 s* |
| Recovery without a restart | *e.g. within 60 s* |

## Safety

- *Where it runs (a test cluster, CI) and what must not be touched.*
- *How to stop it and restore the dependency in one step.*
- *Who is told before it runs, if anyone else shares the environment.*

## Report

*Verdict, the check table with results, latency per phase, what was learned and follow-ups. Keep failed runs in the report: a game day that failed and led to a fix is the most useful kind.*
