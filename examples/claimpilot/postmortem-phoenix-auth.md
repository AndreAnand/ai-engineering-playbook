# Postmortem: traces silently rejected after a Phoenix upgrade

> Filled example of the [AI incident postmortem template](../../03-safety/ai-incident-postmortem.md). A real failure from ClaimPilot, found by the full-stack CI job.

## Summary

In the Docker stack, every trace the copilot exported was rejected by Phoenix with `401 Invalid token`, so no triage was observable. Nothing failed loudly: triage worked, notes were correct, and the exporter dropped spans in the background. The cause was a changed default: Phoenix 23 switches authentication on when it listens on a non-loopback address, which is always the case inside a container. The CI smoke check caught it.

## Impact

| Item | Value |
|---|---|
| Affected | Every trace from the Docker stack (laptop and CI) |
| Duration | From the first run with a recent Phoenix image until the fix, about one day |
| Reached production? | No (no production) |
| Data exposed? | No. Auth was turned **on**, not off |

## Timeline

| When | What happened |
|---|---|
| Sprint 3 | Tracing built and tested with Phoenix running directly on the host (loopback, so auth off) |
| CI, run 1 | Smoke check "traces exported to Phoenix" fails after 20 s; looks like slowness |
| Fix 1 | Phoenix pinned; check waits 90 s and re-triggers a triage. Still fails: "HTTPError" |
| Fix 2 | Check reports the HTTP status and reply; CI prints stack logs on failure |
| CI, run 3 | `HTTP 401: Invalid token`. Phoenix source confirms the new default |
| Fix 3 | `PHOENIX_ENABLE_AUTH=false` for the local stack; port published on 127.0.0.1 only. CI green |

## How it was found

By an end-to-end smoke check that asserts traces arrive, run in CI against the real containers. A unit test could not have found it: the code was correct.

## Root cause

- **Environment drift between test and real setup.** Tracing was verified with Phoenix on the host. The containerised path, the one users run, was never exercised until CI ran the full stack.
- **An unpinned dependency (`latest`) changed a security default.** The change was reasonable (secure by default); the failure mode was silent.
- **The first diagnosis was a guess.** Fix 1 treated it as timing. The check reported only "failed", not why.

## What went well

- The failure was in observability, not in decisions: the routing gates were unaffected.
- Once the check printed the HTTP status, the root cause took one run to find.

## Actions

| Action | Type | Done |
|---|---|---|
| Pin Phoenix to a tested version | Prevent | ✅ |
| Set auth explicitly in the local stack; publish the port on loopback only | Prevent | ✅ |
| Smoke checks report status codes and replies, not just pass/fail | Detect | ✅ |
| CI prints container logs when the full-stack job fails | Detect | ✅ |
| Dependabot limited to minor and patch versions; majors planned by hand | Prevent | ✅ |
| Production: Phoenix with auth on and a system API key sent by the exporter | Prevent | Planned (Sprint 4) |

## Lessons

Make a failing check say *why* before trying a second fix: the first fix here was a guess, and the second one only added diagnostics. And test the path users actually run: "works on my host" was true and irrelevant.
