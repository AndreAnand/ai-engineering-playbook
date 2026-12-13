# AI incident postmortem

*Blameless: the question is how the system let this happen, not who did it. Write it within a week, while the evidence is fresh. An eval regression caught before release counts as an incident too: it is the cheapest kind.*

## Summary

*Two or three sentences: what went wrong, who or what was affected, and how it was found.*

## Impact

| Item | Value |
|---|---|
| Affected cases / users | |
| Duration | |
| Reached production? | |
| Data exposed? | |

## Timeline

| When | What happened |
|---|---|
| | |

## How it was found

*Which test, metric, user or alert caught it. If it was luck, say so: that is a finding.*

## Root cause

*Go past the first answer. For AI systems, check these in particular:*

- *Was the decision made by code or by the model? Should it have been the other?*
- *Did the evals share the mistake (same author, same assumption, labels derived from the system)?*
- *Was the failing case in the test data at all?*

## What went well

## Actions

| Action | Type (prevent / detect / mitigate) | Owner | Due | Done |
|---|---|---|---|---|
| | | | | |

*At least one **detect** action: a test or metric that would have caught this earlier.*

## Lessons

*One to three sentences someone on another team could reuse.*
