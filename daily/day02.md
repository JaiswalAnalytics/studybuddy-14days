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

## Second problem: a key in the wrong file
I copied my real key into `.env.example` by mistake. GitHub's secret scanning blocked the push, so nothing was published. I deleted that key, created a new one, undid the local commit with `git reset --soft`, fixed the file, and pushed again. `.env.example` must only ever hold a placeholder.

## Max tokens: a surprise
I set `max_tokens` to 60, 300, 1000 and 3000 on "explain what an API is in detail", and every reply came back empty with `finish_reason: length`. At 3000, usage showed 2998 of the 3000 output tokens were reasoning. The model I use (`gpt-oss-20b`) thinks before it answers, and that thinking counts against the cap.

Then I tried a shorter question ("in 2 sentences"):

| Setting | Output tokens | Thinking tokens |
|---|---|---|
| No cap | 219 | 165 |
| `reasoning_effort=low` | 57 | 6 |
| `reasoning_effort=medium` | 166 | 112 |

The visible answer was about the same length each time, but low effort used about a quarter of the tokens. My guess is that "in detail" prompts trigger more thinking, but I haven't tested that.

## What I learned about running code
- A script that creates `ChatGroq` directly needs `load_dotenv()`. Scripts that use `get_llm()` get it for free.
- `python daily/file.py` couldn't import my `studybuddy` package, but `python -m daily.file` from the project root could.

## Project task
Added `studybuddy/llm.py` with `get_llm()`, which returns my chat model with `reasoning_effort="low"` by default (adjustable), plus `.env.example` and `requirements.txt`.
