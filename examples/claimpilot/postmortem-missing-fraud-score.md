# Postmortem: a failed fraud lookup was read as "no fraud"

> Filled example of the [AI incident postmortem template](../../03-safety/ai-incident-postmortem.md). A real defect in ClaimPilot, found by reading the code while writing the [runbook](runbook.md), before any user was affected.

## Summary

When the fraud score could not be read, the agent skipped the anti-fraud rule and recommended an ordinary next step. In a replay with the fraud query broken, all 15 suspicious claims in the golden set were misrouted, and two were recommended for settlement. Every eval was green, because no test case had a missing score and the oracle that writes the labels made the same mistake.

## Impact

| Item | Value |
|---|---|
| Affected cases | Any claim whose fraud lookup fails or returns no row; 15 of 15 suspicious golden cases in the replay |
| Duration | Present until the fix on 24 December 2026; start not traced |
| Reached production? | No (no production) |
| Data exposed? | No |

## Timeline

| When | What happened |
|---|---|
| 14 Dec 2026 | Game-day notes list "anti-fraud routing must not silently default to no fraud" as a scenario still to test |
| 24 Dec 2026 | Writing the runbook raises the question "what does the user get when this fails?"; the code has no answer |
| 24 Dec 2026 | Reproduced with stand-in connectors, then with the fraud query broken in a real Postgres |
| 24 Dec 2026 | Fix, regression tests and new eval gates written |

## How it was found

By filling in the "Failure modes" table of a runbook. No test, eval or alert caught it. The scenario had been written down ten days earlier as a future game day, so this was a known question that nobody had answered yet.

## Root cause

- **Missing was treated as safe.** The rule was "score exists and is at least 50". With no score, the claim went on to the next rule. The procedure puts the anti-fraud check before any other action, so without a score no other action is allowed.
- **The eval shared the mistake, again.** The oracle turned "no row" into 0. This is the pattern from the [routing postmortem](postmortem-antifraud-routing.md): agent and labels agreed, and both were wrong.
- **The test data was too clean.** All 3,000 synthetic claims have a score. A real warehouse that loads overnight would have none for today's claims, the very ones being triaged.
- **A warning was mistaken for a control.** A failed query added a line at the bottom of the note, under a confident recommendation. An empty result added nothing.

## What went well

- The decision is code, so the fix was one rule with tests.
- With the warehouse fully down, the agent already failed with an error instead of guessing.

## Actions

| Action | Type | Done |
|---|---|---|
| No score → "Check the fraud score by hand before any other action" ([agent #6](https://github.com/AndreAnand/claimpilot-agent/pull/6)) | Prevent | ✅ |
| The guard rejects a model's note that hides the missing score | Prevent | ✅ |
| Oracle: a missing score is not 0 ([evals #5](https://github.com/AndreAnand/claimpilot-evals/pull/5)) | Detect | ✅ |
| Eval gate: query error, no row and empty score, on three claim profiles | Detect | ✅ |
| "When it fails" row in the [connector review](../../03-safety/connector-security-review.md), and a missing-data check in the [game day](../../02-quality/game-day.md) template | Prevent | ✅ |
| Game day with a slow or failing warehouse, in CI | Detect | Planned |

## Lessons

For every input to a safety decision, ask what happens when it is missing, and test that case. "No data" must stop the decision or send it to a person: it is never the same as "no problem".
