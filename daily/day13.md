# Day 13: My first AI agent in n8n

![Day 13 challenge card](day13-card.png)

*Challenge card by Indian Data Club and Codebasics.*

![StudyBuddy agent](day13-agent.png)

Chat Trigger, AI Agent, Groq `gpt-oss-20b`, Simple Memory (5), Wikipedia and Calculator.

## Tests
| Message | What happened |
|---|---|
| I am studying star schemas | Explained it, no tool |
| Who is Ralph Kimball? | Used Wikipedia |
| 1250 rows a day for 365 days | Used Calculator: 456,250 |
| What topic did I say? | First try said "data warehousing"; after a fresh chat, "star schemas" |

## What went wrong
- At first Memory and Tools weren't attached. The model tried to call a tool it didn't have ("Tool choice is none, but model called a tool"), and it couldn't remember.
- One answer said star schema dimensions are normalized. They are usually denormalized.

## Workflow vs agent
I use a fixed workflow when the steps are always the same, and an agent when the right step depends on the question.