# Postmortem: eval report step failing only in the container

> Short-form example of the [AI incident postmortem template](../../03-safety/ai-incident-postmortem.md). Not every incident needs a long document; this one needed half a page.

## Summary

After Promptfoo passed all 85 golden tests in CI, the step that writes the summary report crashed with `FileNotFoundError`. It located the `reports/` folder relative to its own source file. In the repository that is the repo root; installed as a package in the evals container, it pointed into `site-packages`.

## Impact

CI red for one run; no effect on eval results, which had already passed.

## How it was found

The full-stack CI job, once the earlier Phoenix failure stopped hiding it. The step had never run in a container before.

## Root cause

A path computed from `__file__` assumes the code runs from a source checkout. Packaging breaks that assumption. Nothing tested the installed layout.

## Actions

| Action | Type | Done |
|---|---|---|
| Find the repo from the working directory (or `CLAIMPILOT_EVALS_ROOT`), not from `__file__` | Prevent | ✅ |
| Unit test that reproduces the installed layout | Detect | ✅ |

## Lessons

A failing step can hide the next one. When the first fix makes CI go further, expect a second failure and budget for it.
