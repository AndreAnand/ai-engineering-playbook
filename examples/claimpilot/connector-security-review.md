# Connector security review: ClaimPilot claims MCP server

> Filled example of the [connector security review template](../../03-safety/connector-security-review.md). Reviews for all ClaimPilot connectors: [claimpilot-platform/docs/security](https://github.com/AndreAnand/claimpilot-platform/blob/main/docs/security/connector-reviews.md).

## Review

| Item | Answer |
|---|---|
| Name and version | claimpilot-mcp 0.1.0 (FastMCP), first-party |
| Purpose | Read a claim, its policy, history, garage and attachment text for triage |
| Reads | SinistraNet API: claims, policies, garages, attachments |
| Writes | None. All tools annotated read-only; the legacy token is read-only |
| Credential | `LEGACY_API_TOKEN` from the environment; inbound bearer token `MCP_AUTH_TOKEN` |
| Runs where | Customer network (Docker Compose, later Kubernetes) |
| Untrusted input | Yes: attachment text and free-text circumstances. Wrapped as untrusted content, scanned, flagged; server instructions forbid following it |
| External communication | None: the only outbound call is to SinistraNet |
| Data minimisation | IBAN and account-holder name dropped in the anti-corruption layer; tested |
| Logging | One JSON audit line per tool call (tool, ids, outcome, latency); no payloads |
| When it fails | Claim unreadable: no note. Policy unreadable: the note says to check cover by hand. Garage or quote unreadable: a data warning in the note |
| Kill switch | `docker compose stop claims-mcp`, or rotate `MCP_AUTH_TOKEN` |
| Owner after hand-off | Atlas integration team |

## Trifecta verdict

| Private data | Untrusted content | External comms | Verdict |
|---|---|---|---|
| Yes, minimised | Yes, attachments | No | Acceptable: two legs. Design rule: the agent never gets a send or write tool without human approval |
