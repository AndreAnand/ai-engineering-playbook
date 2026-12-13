# Hiring rubric: AI engineer

*Score each dimension 1–4 from evidence in the interviews, not from the CV. Write the evidence next to the score. Decide the bar before the first candidate: e.g. no dimension below 2, and at least two at 3 or above.*

| Dimension | 1: Not yet | 2: Developing | 3: Strong | 4: Exceptional |
|---|---|---|---|---|
| **Software engineering** | Code works only for the happy path | Clean code, some tests | Designs for change; tests the risky parts first | Raises the standard of the code around them |
| **LLM system design** | Puts everything in one prompt | Knows tools, retrieval and agents | Chooses what the model should *not* decide, and why | Designs fallbacks, guards and cost limits from the start |
| **Evaluation mindset** | "It looked right on my examples" | Writes test cases for outputs | Separates gates from tracked metrics; knows about held-out data | Spots when the evals share the system's blind spot |
| **Security and data care** | Doesn't consider injection or data exposure | Knows the risks by name | Applies least privilege and minimisation unprompted | Can explain the lethal trifecta for a given design and break it |
| **Working with the business** | Talks only in technical terms | Explains clearly when asked | Turns a vague request into a measurable goal | Changes the plan because of what users actually need |
| **Ownership** | Stops at "merged" | Follows up when asked | Watches their feature in production | Writes the runbook nobody asked for |

## Red flags

- Can't explain how they would know their system is wrong.
- Treats a demo as proof.
- Blames the model for every failure.

## Green flags

- Talks about a failure and what they changed because of it.
- Asks who makes the final decision before designing anything.
