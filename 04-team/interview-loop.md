# Interview loop: AI engineer

*Four interviews, about four hours in total. Each one scores specific dimensions of the [hiring rubric](hiring-rubric-ai-engineer.md), so none is skipped. Only "working with the business" is scored twice, on purpose: once by the hiring manager, once by the people who would work with the candidate.*

| # | Interview | Length | Scores | Interviewer |
|---|---|---|---|---|
| 1 | Hiring manager conversation | 45 min | Working with the business, ownership | AI Engineering Manager |
| 2 | Practical: evaluate a small LLM feature | 75 min | Software engineering, evaluation mindset | Two engineers |
| 3 | System design: an agent on a legacy system | 60 min | LLM system design, security and data care | Senior engineer |
| 4 | Domain and team | 45 min | Working with the business | Domain expert + a peer |

## 2. Practical exercise

Give the candidate a working but flawed feature: a small script that classifies support tickets with an LLM (a mock model is fine), with five example tickets.

Ask them to:

1. Write tests or evals they would trust before shipping it.
2. Find what is wrong. Plant two issues: one decision that should be a rule in code, and one input that contains an instruction.
3. Explain what they would measure in production.

*What you learn: whether they test the risky parts first, and whether they notice the planted problems without being told.*

## 3. System design prompt

"An insurer wants an assistant that prepares a triage note for each new claim. The data is in a 15-year-old system with a REST API and a data warehouse. Attachments are PDFs sent by customers and garages. Design it."

Listen for:

- What the model decides and what code decides.
- How attachments are treated (untrusted content).
- Read-only access, personal data minimisation.
- How they would evaluate it, and with whose labels.
- What happens when the model is down.

## After the loop

- Each interviewer writes scores and evidence **before** the debrief.
- The debrief starts with the lowest score and its evidence.
- The hiring manager decides, against the bar written beforehand.
