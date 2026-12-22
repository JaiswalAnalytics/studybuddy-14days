
# Day 1: What is an AI agent?

![Day 1 challenge card](day01-card.png)

*Challenge card by Indian Data Club and Codebasics.*

## My definition
An AI agent uses an LLM to understand a task, then uses tools and takes several steps to get it done. A chatbot only replies, while an agent acts.

**Two ideas from a comment on my post:** an agent is defined by *agency* (it chooses its own actions and next steps) and *autonomy* (how much it can do without a human stepping in).

## AI, ML, DL and GenAI
![My circles drawing](day01-circles.jpg)

| Layer | In my words | Example 1 | Example 2 |
|---|---|---|---|
| AI | Machines doing tasks that need smart behaviour | Chess program with rules | Lift scheduling |
| ML | Trained on data to predict | Spam filter | Loan default prediction |
| DL | ML using many-layered neural networks | Face unlock | Voice typing |
| GenAI | Generates new content | ChatGPT / Claude | Image generator |

## Same question, different answers
One chatbot gave a numbered list with a job-search example, and the other gave plain lines that described the loop of act, check and repeat. The core idea matched, but wording, format and examples differed, because models sample from likely tokens rather than always picking the same one.

## Hallucination test
I tried to make Gemini hallucinate in four ways:

| Test | Result |
|---|---|
| A research paper I made up | Said it couldn't find it and didn't invent a summary |
| A DAX function I made up (SMARTROLLING) | Said it doesn't exist and showed real rolling-average patterns |
| The principal of my school | Gave the correct name |
| The principal of a school that closed long ago | Said it couldn't find any information |

I expected the closed school to be where it started guessing, but it said it didn't know. Chatbots are better at this than I assumed, so the bigger risks are probably invented numbers, details and links.

For StudyBuddy, this is the behaviour I want on Day 11: answer from my notes, and say "I don't know" when they don't cover the question.
