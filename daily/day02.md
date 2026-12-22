# Day 2: Setup and my first LLM call

![Day 2 challenge card](day02-card.png)

*Challenge card by Indian Data Club and Codebasics.*

## What I set up
A virtual environment, a Groq API key kept in `.env` (git-ignored), and LangChain.

## Problem I hit
My first call failed with a 404: the model `llama-3.3-70b-versatile` wasn't available on my account. I checked Groq's current model list and switched to `openai/gpt-oss-20b`. Model names and access change, so check the provider's docs.

## Three system messages (question: "Explain what an API is")
| Persona | What changed |
|---|---|
| Patient teacher | Plain words, restaurant-menu analogy |
| Strict examiner | Formal definition with protocols and data formats |
| Cricket friend | Umpire analogy, casual tone |

## Temperature 0 vs 1
At temperature 0 the two runs were identical, word for word. At temperature 1 they differed: one kept the umpire analogy and the other switched to a "playbook" analogy. Higher temperature lets the model pick less likely tokens.

## Something I noticed
The cricket umpire analogy sounds good but isn't quite right, since an umpire doesn't tell the batsman what to do. A fluent answer can still be slightly wrong.

## Project task
Added `studybuddy/llm.py` with a `get_llm()` function that returns my chat model, plus `.env.example` and `requirements.txt`.
