# Operating model for an AI engineering team

*A starting shape for a team of 5–10 building AI features on top of existing systems. Adapt the names; keep the responsibilities explicit.*

## Roles

| Role | Owns | Typical profile |
|---|---|---|
| **AI Engineering Manager** | Delivery, people, priorities, the eval policy, stakeholder trust | Former engineer; can read the code and the eval reports |
| **AI / ML engineer** | Agent and pipeline code, prompts, model integration, evals | Strong software engineer first; LLM experience second |
| **Forward Deployed Engineer** | The customer's systems and data, connectors, on-site discovery | Integration-minded; comfortable in front of customers |
| **Platform engineer** | Gateway, observability, deployment, cost controls | Infrastructure and security background |
| **Domain expert** (shared) | Procedures, golden-set review, acceptance | From the business; 20–30 % of their time |
| **Security partner** (shared) | Connector reviews, red-team scope | From the security team |

## Who decides what

| Decision | Proposes | Decides | Consulted | Informed |
|---|---|---|---|---|
| Eval thresholds | AI engineer | AI Engineering Manager + business owner | Domain expert | Team |
| New connector or tool for an agent | FDE | Security partner | AI Engineering Manager | Team |
| Model or provider change | AI engineer | AI Engineering Manager | Platform, security | Users |
| Release to users | AI Engineering Manager | Business owner | Team | Support |
| Architecture (ADR) | Any engineer | Tech lead or manager | Team | Stakeholders |

## Rituals

| Ritual | Cadence | Purpose | Output |
|---|---|---|---|
| Planning | Every 2 weeks | Agree the next increment against the engagement brief | Sprint goal |
| **Eval review** | Weekly | Read the eval report together; triage failures | Issues, label disputes |
| **Trace review** | Weekly, 30 min | Read 10 real traces end to end | Findings, quick fixes |
| Sprint review | Every 2 weeks | Demo to the business; risk register | Decisions, updated risks |
| Retro | Every 2 weeks | Improve how we work | 1–2 actions |
| Postmortem | After any incident | Learn without blame | [Postmortem](../03-safety/ai-incident-postmortem.md) |

*The eval and trace reviews are what make an AI team different from a feature team. They keep everyone looking at what the system actually does, not what the demo showed.*

## Definition of done for an AI feature

- Code reviewed and tested; decisions that must always be right are in code.
- Eval gates pass; new behaviour has golden cases.
- Traces show every step; cost and latency are measured.
- Connector reviews current; no new trifecta exposure.
- [Runbook](../01-delivery/runbook-template.md) and ADRs updated.
