
# Day 1: What is an AI agent?

![Day 1 challenge card](day01-card.png)

*Challenge card by Indian Data Club and Codebasics.*

## My definition
An AI agent uses an LLM to understand a task, then uses tools and takes several steps to get it done. A chatbot only replies, while an agent acts.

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

## Hallucination I caught
I tried to make a chatbot hallucinate with a fake research paper and a fake DAX function. It refused both times, which shows models are better at this than they used to be. Hallucinations are harder to trigger with obvious fakes and more likely with obscure local facts, exact numbers and made-up citations. This is why StudyBuddy will answer from my own notes and say "I don't know" when they don't cover a question.
