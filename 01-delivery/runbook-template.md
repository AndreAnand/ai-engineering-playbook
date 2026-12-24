# Runbook: *system name*

*For the person on call who did not build the system. Every command is copied from a terminal where it worked, not written from memory. If a step needs explaining out loud, it isn't finished.*

## At a glance

| Item | Answer |
|---|---|
| What it does | *one sentence, in the users' words* |
| What it never does | *e.g. never writes to the system of record, never decides for the user* |
| Users and hours | |
| Owner and escalation | *role, channel, who is next* |
| Runs where | |
| Depends on | *each one also has a row under Failure modes* |

## Is it healthy?

| Check | Command or link | Healthy looks like |
|---|---|---|
| Service answers | | |
| End-to-end check | | *a real request with a known answer, not just a health endpoint* |
| Model path | | *share of requests served by the fallback* |
| Traces arrive | | |

## Failure modes

*One row per dependency. Cover "dead" and "slow" separately: they fail differently. Say what the user sees, because that is how the incident will be reported.*

| Symptom | Likely cause | What users still get | First action |
|---|---|---|---|
| | *model gateway down* | | |
| | *model gateway slow or hung* | | |
| | *data source down* | | |
| | *data source answers, but with an error or no rows* | | |
| | *the model's output is being rejected* | | |

## Stop and switch back

*From least to most drastic. Each is one command, tried by someone before go-live.*

| Action | Command | What users lose |
|---|---|---|
| Turn the model off, keep the service | | |
| Cut off one connector | | |
| Stop everything | | |

## Routine tasks

| Task | When | How |
|---|---|---|
| Rotate credentials | | |
| Change the model or prompt | | [Rollout checklist](../02-quality/model-rollout-checklist.md) |
| Run the evals | | |
| Review the fallback rate and a sample of traces | *weekly* | |

## Known limits

*What the system gets wrong or cannot do today, and what to do instead. The most honest section is the one the next team will use most.*

## Last tested

| Date | Who (not the author) | What they ran | What was missing |
|---|---|---|---|
| | | | |
