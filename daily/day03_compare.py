import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

prompts = [
    "What is generative AI? Answer in one line.",
    "Explain the difference between SQL WHERE and HAVING in 3 lines.",
    "Write a 2-line interview answer to 'Tell me about yourself' for a fresher data analyst.",
]

models = {
    "groq large (gpt-oss-120b)": ChatGroq(model="openai/gpt-oss-120b", temperature=0.3),
    "groq small (gpt-oss-20b)": ChatGroq(model="openai/gpt-oss-20b", temperature=0.3),
    "local (llama3.2:1b)": ChatOllama(model="llama3.2:1b", temperature=0.3),
}

# Warm up the local model so loading time doesn't count against it
models["local (llama3.2:1b)"].invoke("hi")

lines = ["# Day 3 results\n"]
for i, prompt in enumerate(prompts, 1):
    lines.append(f"\n## Prompt {i}: {prompt}\n")
    for name, model in models.items():
        start = time.time()
        reply = model.invoke(prompt)
        seconds = time.time() - start
        text = reply.content.strip()
        print(f"\n[{name}] {seconds:.1f}s\n{text}")
        lines.append(f"### {name} ({seconds:.1f}s)\n{text}\n\nQuality (1-5): \n")

with open("daily/day03_results.md", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print("\nSaved to daily/day03_results.md")