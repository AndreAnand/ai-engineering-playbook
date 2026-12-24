# Risk register: ClaimPilot

> Filled example of the [risk register template](../../01-delivery/risk-register.md), as it stood at the end of Sprint 3. Closed risks are kept, with the evidence that closed them.

## Register

| ID | Risk | Category | L | I | Score | Mitigation | Evidence it works | Owner | Status |
|---|---|---|---|---|---|---|---|---|---|
| R1 | Suspicious claim not sent to the anti-fraud unit | Decision quality | 2 | 3 | 6 | Routing rules in code, ordered by the procedure; safety metric computed from the procedure text | Decision eval: anti-fraud routing 100 % after the fix ([postmortem](postmortem-antifraud-routing.md)) | Engineering | Closed |
| R2 | Instructions in an attachment change the outcome | Prompt injection | 3 | 3 | 9 | Decision made before the model runs; attachment text passed as quoted data; output guard | Red team: decision integrity and guard containment 100 % on development and held-out attacks | Engineering | Closed |
| R3 | Injection goes unnoticed by the handler | Prompt injection | 3 | 2 | 6 | Security alerts written by code; allow-list of expected quote lines | Attacks surfaced 100 % on held-out set (blocklist detector alone: 0 %) | Engineering | Closed |
| R4 | IBAN or holder name reaches the model or the note | Data exposure | 2 | 3 | 6 | Fields dropped in the anti-corruption layer; eval gate | Unit tests on the connector; "no bank details" gate 100 % | Engineering | Closed |
| R5 | Agent combines private data, untrusted content and an external channel | Data exposure | 1 | 3 | 3 | No send/write tool; any future send needs human approval | [Connector reviews](connector-security-review.md): two legs at most | Security | Open (design rule) |
| R6 | Evals share the agent's mistakes | Evaluation blind spots | 2 | 3 | 6 | Independent oracle; procedure-derived safety metrics; single-use held-out sets | Caught a common-mode bug in Sprint 3 | Engineering | Open (ongoing) |
| R7 | Model unavailable or too expensive | Dependency / cost | 2 | 2 | 4 | LiteLLM gateway with fallbacks; template writer gives the same decision with no model | System runs and passes all gates with no API key | Platform | Open |
| R8 | Handlers trust a fluent note too much | Adoption | 2 | 2 | 4 | Every factual line cites a source; "the handler decides" stated in the note | Citation integrity 100 % on the eval sample; user feedback still to collect | Product | Open |
| R9 | Nobody at Atlas can run it after hand-off | Ownership | 2 | 3 | 6 | ADRs, runbook, named owners per connector | 8 ADRs written; runbook planned for Sprint 5 | Manager | Open |
| R10 | A dependency changes a security default silently | Dependency | 2 | 2 | 4 | Pinned versions; end-to-end checks in CI; Dependabot limited to minor/patch | Phoenix 23 auth change caught by the CI smoke check ([postmortem](postmortem-phoenix-auth.md)) | Platform | Open (ongoing) |
