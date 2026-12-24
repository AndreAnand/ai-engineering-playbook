# Connector security review

*One page per connector (MCP server, API tool, database access) before an agent can use it. Reviewed again when its tools, data or credentials change.*

## The lethal trifecta check

An agent is exposed when one setup combines all three:

1. **Private data** it can read,
2. **Untrusted content** it reads (documents, emails, web pages, free text from users),
3. **A way to communicate externally** (send email, call a URL, write to a shared place).

With all three, injected text can make the agent send private data out. **Allow two at most, or put a human approval on the third.**

## Review

| Item | Answer |
|---|---|
| Name and version | *pinned version; first-party or vendor* |
| Purpose | *the job it does for the agent* |
| Reads | |
| Writes | *ideally none; if any, list them and how they are approved* |
| Credential | *where it comes from, scope, rotation* |
| Runs where | *customer network, vendor cloud, laptop* |
| Untrusted input | *yes/no; what it is; mitigation* |
| External communication | *yes/no; where to* |
| Data minimisation | *fields dropped at the boundary* |
| Logging | *what is logged; confirm payloads and personal data are not* |
| When it fails | *what the agent does on an error, a timeout and an empty answer; a decision that needs this data must stop or escalate* |
| Kill switch | *the one command or action that stops it* |
| Owner after hand-off | |

## Trifecta verdict

| Private data | Untrusted content | External comms | Verdict |
|---|---|---|---|
| | | | |

## Sign-off

| Role | Name | Date |
|---|---|---|
| Engineering | | |
| Security | | |
