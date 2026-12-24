# Engagement brief: ClaimPilot at Atlas Assurances

> Filled example of the [engagement brief template](../../01-delivery/engagement-brief.md). Atlas Assurances is fictional and all data is synthetic. The decisions and numbers come from the [ClaimPilot](https://github.com/AndreAnand/claimpilot-platform) build.

## Problem

Motor claims handlers spend about 40 minutes per new claim gathering data before they can triage it: the claim, the policy, the garage, the quote, the claim history and the fraud signals sit in four places. Triage must happen within 48 working hours of the declaration (procedure PRO-SIN-AUTO-004 §2).

## Measure of success

| Measure | Today | Target | How it will be measured |
|---|---|---|---|
| Time to a triage-ready file | ~40 min | < 2 min, with sources | Timed sample of handler sessions |
| Suspicious claims sent to the anti-fraud unit (score ≥ 50) | Depends on the handler | 100 % | Decision eval on the golden set |
| Bank details in any note | n/a | 0 | Eval gate on every release |
| Handler trust | n/a | Note used without rework in most cases | Acceptance rate after pilot |

## Users and decisions

Claims handlers use the note. **The handler makes every decision**: cover, payment, anti-fraud referral. The copilot recommends a next step, shows its sources and flags anything suspicious. It never writes to the claims system.

## Scope

| In scope | Out of scope (for now) |
|---|---|
| New motor claims, French procedure PRO-SIN-AUTO-004 | Other lines of business |
| Read-only access to claims API and warehouse | Any write-back to SinistraNet |
| Text attachments (quotes, letters) | Photos and scanned forms |

## Constraints

- Read-only access only; a dedicated database role on curated views.
- Personal data minimised: IBAN and account-holder name never leave the connector.
- Attachments come from customers and garages: treat them as untrusted.
- Must work without a model (outage, budget, review environments).

## Systems and data

| System | Owner | Access we get | Notes |
|---|---|---|---|
| SinistraNet REST API | Claims IT | Read-only token | French field names, legacy formats |
| Data warehouse (`marts`) | Data platform | `copilot_readonly` role | Same fraud score as the BI dashboard |
| Procedure PRO-SIN-AUTO-004 | Claims operations | Document | Source of truth for the rules |

## Risks

1. A wrong routing that looks plausible (paying a suspicious claim).
2. Instructions hidden in an attachment changing the outcome.
3. Personal data reaching the model or the logs.

Full list: [risk register](risk-register.md).

## Plan

| Stage | Sprint | Output | Exit criterion | Status |
|---|---|---|---|---|
| Discover | 1 | Knowledge pack, findings | Findings confirmed | ✅ |
| Connect | 1 | Two read-only MCP servers, security reviews | Reviews done, policy tests pass | ✅ |
| Build | 2 | Copilot: decide in code, write with the model, guard | Correct note for 61 synthetic claims | ✅ |
| Prove | 3 | Eval suite and report | All gates at 100 % | ✅ |
| Ship | 4 | Kubernetes, gateway, dashboards | Rollout checklist complete | In progress |
| Hand off | 5 | Runbook, specs, demo | Customer team runs it alone | Planned |

## Sign-off

None: the customer is fictional. In a real engagement, the business owner, the technical owner and security sign here before the build starts.
