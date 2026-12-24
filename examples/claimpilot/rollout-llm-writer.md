# Rollout plan: switching ClaimPilot's writer from template to Claude

> Filled example of the [model rollout checklist](../../02-quality/model-rollout-checklist.md). This change is planned, not done: ClaimPilot currently runs with the deterministic template writer, so the "after" values are still empty.

**Change:** `LLM_MODE=offline` (template writer) → `LLM_MODE=llm`, using the `triage-writer` route in the LiteLLM gateway (Claude), with `triage-writer-fast` as fallback and the template behind both.

**Why:** template notes are correct but stiff. A model can summarise free-text circumstances and attachments in plain language. The decision does not change: it is computed in code before the model runs (ADR 0005).

## Before

- [x] Reason written down: ADR 0005, ADR 0006.
- [ ] All eval gates pass with `LLM_MODE=llm`. *The suite already runs against the mock route; to repeat with the real model.*
- [ ] Red team with a **new** held-out set (the previous one has influenced the design).
- [ ] Cost per note on the 85 golden cases: before 0 € (template) / after ___.
- [ ] Latency p50 / p95: before ~0.4 s (traced) / after ___.
- [x] Fallback tested: guard rejection, gateway down or gateway hung → template note, same decision.
- [ ] Fallback model has time to answer. *Not yet: the gateway waits up to 90 s for the first model, but the agent stops at 20 s. If the provider hangs, users get the template and `triage-writer-fast` is never tried. Lower the gateway timeout, then test it.*
- [x] Data handling unchanged: the model receives the minimised claim and quoted attachment text only.
- [x] One-step switch back: `make llm-off` (sets `LLM_MODE=offline`).

## During

- [ ] Stage 1: internal reviewers only, one week.
- [ ] Stage 2: 10 % of handlers, two weeks; go/no-go by the business owner.
- [ ] Watched: guard rejection rate, fallback rate, cost per note, handler feedback.
- [ ] Stop if: any safety gate fails on the production sample, or guard rejections exceed 10 %.

## After

- [ ] Compare with the "before" numbers after one week; make fallback rate a gate.
- [ ] Check an LLM judge for note clarity against handler ratings before using its scores.
