# Runbook: ClaimPilot

> Filled example of the [runbook template](../../01-delivery/runbook-template.md). A first draft: commands come from the [platform Makefile](https://github.com/AndreAnand/claimpilot-platform/blob/main/Makefile), behaviour from the [game days](https://github.com/AndreAnand/claimpilot-platform/tree/main/docs/gamedays) and the agent's code. Nobody but its author has followed it yet, so "Last tested" is empty.

Run `make` and `docker compose` commands from the `claimpilot-platform` folder.

## At a glance

| Item | Answer |
|---|---|
| What it does | Prepares a cited triage note for a new motor claim |
| What it never does | Write to the claims system, or decide: the handler does |
| Users and hours | Claims handlers; hours to agree with Atlas (fictional) |
| Owner and escalation | To name before hand-off (risk R9 in the [register](risk-register.md)) |
| Runs where | Docker Compose, or Kubernetes with the Helm chart |
| Depends on | claims MCP → SinistraNet API; warehouse MCP → Postgres; LiteLLM → model provider (only in `llm` mode); Phoenix for traces |

## Is it healthy?

| Check | Command or link | Healthy looks like |
|---|---|---|
| Service answers | `curl -s localhost:8090/health` | `"status":"UP"`, and the expected `llm_mode` |
| End-to-end check | `make smoke` (Kubernetes: `make k8s-smoke`) | All checks pass; SIN-00000042 goes to the anti-fraud unit |
| Model path | `docker compose logs agent`, lines with `"event": "triage"` | In `llm` mode, `"guard": "passed"`. `"fallback"` means the template wrote the note; `issues` says why |
| Traces arrive | http://localhost:6006, project `claimpilot` | A new trace for each triage |

## Failure modes

| Symptom | Likely cause | What users still get | First action |
|---|---|---|---|
| Notes read like a template; `issues` says `writer error` | Gateway down | Same decision, template note. p95 2.7 s in the game day | `docker compose ps litellm`, then its logs |
| Each triage takes about 20 s, then a template note | Gateway or provider hangs | Same decision, template note, at the 20 s deadline | `make llm-off` until the provider recovers |
| Triage page or API returns an error | claims or warehouse MCP down | Nothing: no note rather than a guessed one | `docker compose ps`, restart the connector |
| Note shows a "Data warnings" line starting with `fraud:` | The fraud query failed, the server is up | **An unsafe recommendation:** see Known limits | Treat as an incident. Handlers check the fraud score by hand |
| `issues` lists guard findings (missing section, contradictory recommendation) | The model's draft was rejected | Same decision, template note | Read the traces; if frequent, `make llm-off` |

## Stop and switch back

| Action | Command | What users lose |
|---|---|---|
| Turn the model off, keep the service | `make llm-off` | The model's wording; decisions don't change |
| Cut off the claims connector | `docker compose stop claims-mcp` | All triage |
| Cut off the warehouse | `docker compose stop warehouse-mcp` | All triage |
| Stop everything | `make down` (keeps data) | Everything |

## Routine tasks

| Task | When | How |
|---|---|---|
| Rotate the connector token | On schedule, or after a suspected leak | Change `MCP_AUTH_TOKEN` in `.env`, then `docker compose up -d claims-mcp agent` |
| Change the model or prompt | As needed | [Rollout plan](rollout-llm-writer.md) |
| Run the evals | Before every release | `make evals`, then `make promptfoo` |
| Check the fallback path | Before every release; also in CI | `make gameday`, then `make gameday-slow` |

## Known limits

- **A failed fraud lookup is treated as "no fraud".** If the warehouse is up but the fraud query fails, the score is empty, the anti-fraud rule doesn't fire, and the claim gets an ordinary next step. A failed query leaves a data warning in the note; a query that returns no rows leaves none. Reproduced against the agent with stand-in connectors on 2026-12-24. Until it is fixed, a note without a fraud score must not be used.
- **Photos and scanned forms are not read.** The note lists attachments it did not open.
- **Only new motor claims** under procedure PRO-SIN-AUTO-004.

## Last tested

| Date | Who (not the author) | What they ran | What was missing |
|---|---|---|---|
| Not yet | | | |
