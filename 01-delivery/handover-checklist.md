# Handover checklist

*Handover is finished when the customer's team has run the system without you, not when the documents are delivered. Start it at the beginning of the build: the hard part is finding the owners.*

## Owners

*A named person for each row, agreed before the shadow period. An empty row is a risk for the [risk register](risk-register.md).*

| What | New owner | Backup |
|---|---|---|
| Service and on-call | | |
| Each connector and its credentials | | |
| Business rules in code | | |
| Eval thresholds and golden-set labels | | |
| Model choice and budget | | |

## What changes hands

- [ ] Code, pipelines and images are in the customer's accounts, and the customer's team has deployed from them.
- [ ] Every credential used during the build is rotated, and our access has an end date.
- [ ] The [runbook](runbook-template.md) was followed by someone who didn't write it, and the gaps are fixed.
- [ ] Decision records explain why, including the options we rejected.
- [ ] The evals run in the customer's pipeline, and a failing gate blocks their release.
- [ ] Dashboards, alerts and traces reach the customer's team, not ours.
- [ ] Open risks, known limits and unfinished work are listed, each with an owner.

## Shadow period

*Two weeks is a good default. They run it; we watch and answer questions. Write down every question: each one is a gap in the documents.*

| The customer's team, on their own | Date | Result |
|---|---|---|
| Releases a small change through the eval gates | | |
| Changes one business rule and adds its golden case | | |
| Switches the model off and on again | | |
| Handles one [game day](../02-quality/game-day.md) with the runbook only | | |
| Runs one eval review and one trace review | | |

## Exit criterion

*Every row above is done, and the last week needed no action from us. If we had to step in, fix the cause and restart that week.*

## Sign-off

| Role | Name | Date |
|---|---|---|
| New technical owner | | |
| Business owner | | |
| Delivery lead | | |

## After

- [ ] Our access is removed, and someone checked.
- [ ] A review is booked for 30 days later: fallback rate, incidents, eval results, open questions.
