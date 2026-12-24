# Postmortem: the agent restarted itself during a gateway outage

> Filled example of the [AI incident postmortem template](../../03-safety/ai-incident-postmortem.md). Found by a planned [game day](../../02-quality/game-day.md), not by a user: the cheapest way to find an outage bug.

## Summary

During the first gateway-down game day, ClaimPilot's decisions degraded exactly as designed: with the model gateway scaled to zero, triages returned the same decision with a template note. But the agent pod was **restarted by Kubernetes in the middle of the fault**, and the requests in flight were lost. The model client was a blocking call inside an async request handler, so waiting on the dead gateway froze the whole server, including its health endpoint; the liveness probe timed out and killed the pod.

## Impact

| Item | Value |
|---|---|
| Affected | Every request during a gateway outage; worse with a slow gateway (up to 90 s of freeze per call) |
| Reached production? | No: found in a game day on a test cluster |
| Data exposed? | No |
| Decisions wrong? | No: all answered decisions matched the baseline |

## Timeline

| When | What happened |
|---|---|
| Sprint 4b | Game day scripted: 21 claims × baseline, fault (LiteLLM scaled to 0), recovery |
| Run 1 | 18 fault-phase triages correct; then `/health` stops answering, liveness probe fails, pod restarted; 24 requests lost |
| Same day | Cause found from pod events and code; regression test written and seen failing (*event loop blocked for 1.04 s*) |
| Same day | Fix: model call moved to a worker thread; test passes |
| Run 2 | Game day passes 7/7: 63/63 answered, same decisions, recovery 1 s after restore, no restart |

## How it was found

A scripted game day with a written hypothesis, run against the real server on a real cluster. Unit tests had covered the fallback for months, with a writer that fails instantly; none of them held a request open while a health probe arrived.

## Root cause

- **A blocking call in an async server.** The model client (synchronous, with retries) ran on the event loop. One slow dependency stopped every handler.
- **The fallback was tested for logic, not for time.** Tests proved *what* the fallback returns, never *how long* the server is unresponsive while getting there.
- **Liveness probes turn a freeze into a restart.** In Compose the agent would have frozen and recovered; in Kubernetes it was killed.

## What went well

- The design held: decisions never depend on the model, so no answer was wrong.
- The game day reported *why* it failed (pod events, per-request status), so the cause took minutes to find.

## Actions

| Action | Type | Done |
|---|---|---|
| Model call in a worker thread (`asyncio.to_thread`) | Prevent | ✅ |
| Regression test: a slow-failing writer must not block a heartbeat coroutine | Detect | ✅ |
| Game day runs in CI on every pull request | Detect | ✅ |
| Rule in the agent's `CLAUDE.md`: never block the event loop | Prevent | ✅ |
| [Slow-gateway game day](https://github.com/AndreAnand/claimpilot-platform/blob/main/docs/gamedays/2026-12-14-gateway-slow-kind.md) to set the writer's deadline: 90 s plus a retry became one 20 s deadline | Detect | ✅ |

## Lessons

Test degradation over time, not just its result. A fallback that returns the right answer after freezing the server is not a fallback in an orchestrated environment.
