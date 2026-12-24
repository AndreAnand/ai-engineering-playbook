# AI Engineering Playbook

![ci](https://github.com/AndreAnand/ai-engineering-playbook/actions/workflows/ci.yml/badge.svg)
![license](https://img.shields.io/badge/license-CC%20BY%204.0-green)

**How I run AI engineering work: from the first customer meeting to a system another team can own.**

Every template here comes with a **filled example** from [ClaimPilot](https://github.com/AndreAnand/claimpilot-platform), a claims-triage copilot I built end to end. The examples use real decisions and real findings from that project, including the ones that went wrong. All its data is synthetic.

## Principles

1. **Decide in code, write with the model, guard the output.** Anything that has to be right every time is code with tests. The model explains.
2. **If it isn't measured, it isn't done.** The eval policy is written before the first result, and thresholds don't move to make a release pass.
3. **Least privilege by default.** Read-only connectors, curated tools, personal data minimised at the boundary.
4. **Show the "before" evidence.** A finding that changed the design is worth more than a perfect demo.
5. **Build to hand over.** Decision records, runbooks and traces, so the customer's team can run it without you.

## Contents

| Area | Template | When you use it | ClaimPilot example |
|---|---|---|---|
| Delivery | [Engagement brief](01-delivery/engagement-brief.md) | Week 1: agree the problem, the measure of success and the limits | [example](examples/claimpilot/engagement-brief.md) |
| Delivery | [Risk register](01-delivery/risk-register.md) | Kick-off, then every sprint review | [example](examples/claimpilot/risk-register.md) |
| Delivery | [Architecture decision record](01-delivery/adr-template.md) | Any choice that is expensive to reverse | [real ADRs](https://github.com/AndreAnand/claimpilot-platform/tree/main/docs/adr) |
| Delivery | [Runbook](01-delivery/runbook-template.md) | Before go-live: what the person on call needs when you aren't there | [draft](examples/claimpilot/runbook.md) |
| Delivery | [Handover checklist](01-delivery/handover-checklist.md) | From the start of the build until the customer runs it alone | Planned (Sprint 5) |
| Quality | [Eval policy](02-quality/eval-policy.md) | Before the first eval run | [example](examples/claimpilot/eval-policy.md) |
| Quality | [Model rollout checklist](02-quality/model-rollout-checklist.md) | Before a model, prompt or provider change reaches users | [example](examples/claimpilot/rollout-llm-writer.md) |
| Quality | [Game day](02-quality/game-day.md) | Before trusting a fallback: break a dependency on purpose and check a written hypothesis | [gateway down](https://github.com/AndreAnand/claimpilot-platform/blob/main/docs/gamedays/2026-12-14-gateway-down-kind.md) · [gateway hangs](https://github.com/AndreAnand/claimpilot-platform/blob/main/docs/gamedays/2026-12-14-gateway-slow-kind.md) |
| Safety | [Connector security review](03-safety/connector-security-review.md) | Before an agent gets a new tool or data source | [example](examples/claimpilot/connector-security-review.md) |
| Safety | [AI incident postmortem](03-safety/ai-incident-postmortem.md) | After a wrong decision, a leak, or an eval regression | [routing bug](examples/claimpilot/postmortem-antifraud-routing.md) · [Phoenix auth](examples/claimpilot/postmortem-phoenix-auth.md) · [container path](examples/claimpilot/postmortem-promptfoo-path.md) · [gateway outage](examples/claimpilot/postmortem-gateway-down-gameday.md) · [missing fraud score](examples/claimpilot/postmortem-missing-fraud-score.md) |
| Team | [Operating model](04-team/operating-model.md) | Setting up or reshaping an AI team | — |
| Team | [AI engineer hiring rubric](04-team/hiring-rubric-ai-engineer.md) | Writing a job description and scoring candidates | — |
| Team | [Interview loop](04-team/interview-loop.md) | Designing the interview process | — |
| Team | [30-60-90 onboarding](04-team/onboarding-30-60-90.md) | A new engineer's first three months | — |
| Metrics | [AI delivery metrics](05-metrics/ai-delivery-metrics.md) | Monthly reporting to leadership | [example](examples/claimpilot/metrics-report.md) |

## How to use it

Copy a template into your project, delete the guidance in *italics*, and fill in the rest. Keep the filled documents next to the code they describe, so they change in the same pull requests.

The repository checks itself: CI fails if a template or its filled example loses a required section, if a template is missing from the table above, or if a link inside the playbook breaks (`python scripts/check_playbook.py`).

## About

Written by [Anand](https://github.com/AndreAnand), AI Engineering Manager. Text licensed under [CC BY 4.0](LICENSE): reuse it, adapt it, credit the source.
