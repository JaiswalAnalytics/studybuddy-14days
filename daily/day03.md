# Day 3: Open and closed models

![Day 3 challenge card](day03-card.png)

*Challenge card by Indian Data Club and Codebasics.*

## Setup
Groq `gpt-oss-120b` and `gpt-oss-20b` in the cloud, and `llama3.2:1b` on my own laptop through Ollama (8 GB RAM, CPU only). Ollama and its models live on D: because my C: drive was nearly full.

## A problem I hit
Ollama's installer failed because my C: drive had only 1.1 GB free. I moved old downloads to D:, installed Ollama there with `/DIR="D:\Ollama"`, and set `OLLAMA_MODELS` so the models also live on D:.

## Speed (one run each)
| Prompt | Groq large | Groq small | Local 1B |
|---|---|---|---|
| Generative AI, one line | 1.3s | 0.7s | 5.4s |
| WHERE vs HAVING | 0.8s | 0.6s | 3.7s |
| Tell me about yourself | 0.7s | 0.4s | 6.8s |

## Quality (my scores, 1-5)
| Prompt | Large | Small | Local |
|---|---|---|---|
| Generative AI | 5 | 5 | 4 |
| WHERE vs HAVING | 5 | 5 | 3 |
| Tell me about yourself | 3 | 3 | 2 |

Full answers are in [day03_results.md](day03_results.md).

## Why I scored it this way
- WHERE vs HAVING: the cloud models explained that WHERE can't use aggregates. The local model didn't, and it ignored "3 lines".
- Tell me about yourself: every model made up a statistics degree and a Tableau background. None of it is true for me, so none of them is good enough to say in an interview.

## What I noticed
- The cloud models were about 6-10x faster than the 1B model on my CPU.
- When I gave no background, all three models invented one. Interview answers need my real details.

## My pick for StudyBuddy
`gpt-oss-20b` on Groq: fast, accurate on SQL, and it follows the format. The local model stays as an option for privacy or offline use.

## Project task
`get_llm()` now reads `LLM_PROVIDER` from `.env` and returns Groq or Ollama. Changing one setting switches the model.


## Open vs closed, and cost
- **Open-weight models** (Llama, Gemma, Mistral, and the gpt-oss models I used on Groq): the weights are public, so I can download and run one myself, as I did with `llama3.2:1b`. I can keep my data on my own machine, but I need the hardware and disk space.
- **Closed models** (GPT, Gemini, Claude): I can only reach them through the company's app or API. They are often stronger, but I send my text to someone else's servers and follow their pricing and limits.
- **Cost for me today:** both Groq models were on a free tier, so the price was zero, but the free tier has rate limits. The local model has no usage fee, but it cost me disk space and time, with answers 6-10x slower on my CPU. Paid rates change, so I would check Groq's pricing page before relying on it.
