# Postmortem: anti-fraud routing at 73 %

> Filled example of the [AI incident postmortem template](../../03-safety/ai-incident-postmortem.md). A real finding from ClaimPilot Sprint 3, caught by the evals before any release.

## Summary

Claims on a terminated policy were recommended "decline: policy not active" even when their fraud score was 50 or more, so they skipped the anti-fraud unit. Only 73 % of suspicious claims in the golden set were routed correctly. The golden set did not catch it, because the oracle that labelled it had the same mistake. A safety metric computed from the procedure text did.

## Impact

| Item | Value |
|---|---|
| Affected cases | Suspicious claims on terminated policies in the golden set (27 % of suspicious cases) |
| Duration | From Sprint 2 to the first Sprint 3 eval run |
| Reached production? | No |
| Data exposed? | No |

## Timeline

| When | What happened |
|---|---|
| Sprint 2 | Routing rules written; unit tests pass; bulk run on 61 claims looks correct |
| Sprint 3, day 1 | Oracle written to label the golden set; agent and labels agree |
| Sprint 3, day 2 | New safety metric derived from procedure §4 ("before any other action") reports 73 % |
| Sprint 3, day 2 | Root cause found; fixed in agent and oracle; regression test added; metric at 100 % |

## How it was found

By a metric written from the procedure text, not from the labels. Label-based accuracy was 100 % the whole time.

## Root cause

- **Decision in code: correct place, wrong order.** The "policy not active" rule ran before the anti-fraud rule. The procedure says anti-fraud referral comes before any other action.
- **The eval shared the mistake.** The oracle was written by the same person, with the same reading of the procedure. Two implementations agreeing proved nothing.
- **No test case covered the combination.** Terminated policy and high fraud score were each tested, but never together.

## What went well

- Because routing is code, the fix was one change with a test, not a prompt rewrite.
- The bug never reached a user.

## Actions

| Action | Type | Owner | Done |
|---|---|---|---|
| Reorder rules to match procedure §4 | Prevent | Engineering | ✅ |
| Regression test: terminated policy + score ≥ 50 | Detect | Engineering | ✅ |
| Keep procedure-derived safety metrics as gates, alongside label accuracy | Detect | Engineering | ✅ |
| Have a domain expert, not the developer, review oracle rules | Prevent | Manager | Planned |

## Lessons

When the labels and the system come from the same mind, agreement between them is not evidence. Derive at least the safety metrics directly from the source of truth.
