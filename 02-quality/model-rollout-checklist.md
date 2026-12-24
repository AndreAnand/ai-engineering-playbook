# Model rollout checklist

*Use it for any change users will notice: a new model, a new provider, a prompt change, a new tool for an agent. Tick every line or write why it doesn't apply.*

## Before

- [ ] The change and its reason are written down (ticket or ADR).
- [ ] All eval gates pass on the new configuration, and the report is linked.
- [ ] Red-team suite run, including the held-out set.
- [ ] Cost per transaction measured on the golden set: before ___ / after ___.
- [ ] Latency p50 / p95 measured: before ___ / after ___.
- [ ] Fallback path tested: what users get when the model is slow, down or rejected by the guard.
- [ ] One deadline covers the whole model call, retries and fallback model included, and the fallback model has time to answer within it.
- [ ] Data handling unchanged, or the [connector security review](../03-safety/connector-security-review.md) updated.
- [ ] The configuration can be switched back in one step (gateway route, feature flag or config value), and someone has tried it.

## During

- [ ] Rollout in stages: *internal users → a share of traffic → everyone*, with a named go/no-go owner per stage.
- [ ] Watched live: error rate, fallback rate, guard rejection rate, cost, user feedback.
- [ ] Stop conditions agreed in advance: *e.g. guard rejections above X %, any safety gate failing in production sampling.*

## After

- [ ] Metrics compared with the "before" numbers after one week.
- [ ] Users and support told what changed.
- [ ] Runbook and ADRs updated.
- [ ] Old configuration removed once no longer needed.
