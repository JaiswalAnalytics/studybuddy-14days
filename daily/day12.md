# Day 12: Introduction to n8n

![Day 12 challenge card](day12-card.png)

*Challenge card by Indian Data Club and Codebasics.*

![My first n8n workflow](day12-workflow.png)

## The workflow
Manual Trigger, HTTP Request (Wikipedia summary of "Star schema"), Edit Fields, and a Basic LLM Chain with a Groq model.

## In my words
- **Trigger:** starts the workflow.
- **Node:** does one job and passes its result on.
- **JSON items:** the data moving between nodes, as named fields.
- **Expressions:** `{{ $json.title }}` picks a field from the previous node.
- **Credentials:** hold the API key, so it isn't typed into the workflow.

## What I learned
A pinned node reuses saved data. My first green run didn't call Wikipedia, so I unpinned it and ran it again.

## Python vs n8n
In Python I wrote the prompt chain as code. In n8n I connected boxes and could see what each step passed on.