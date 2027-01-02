<div align="center">

# 🎓 StudyBuddy

### An AI interview-prep assistant for Data & BI Analyst roles

*Built in public during the **14 Days of AI Agents** challenge by Indian Data Club × Codebasics*

![Challenge](https://img.shields.io/badge/Challenge-14%20Days%20of%20AI%20Agents-84cc16?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Day%2013%20of%2014-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-🦜-1C3C3C?style=for-the-badge)
![n8n](https://img.shields.io/badge/n8n-Workflows-EA4B71?style=for-the-badge)

`#14DaysOfAIAgents`

</div>

---

## 🎯 Why I'm building this

I'm a data analyst preparing for interviews. I want one assistant that quizzes me on SQL, Power BI and Python, practises my own project stories with me, and eventually helps me find remote roles that fit my skills.

## ✨ What StudyBuddy will do

| Feature | Description | Day |
|---|---|---|
| 💡 Explain | Explains any concept at my level and turns it into revision points | 4 |
| 🗂️ Flashcards and quizzes | Makes mock interview questions as clean, structured data | 5 |
| 💬 Remembers | Keeps context across a practice chat | 6 |
| 🌐 Web app | Runs in the browser with Streamlit | 7 |
| 📄 Reads my notes | Loads and summarises my own study documents | 8 |
| 🔍 Finds by meaning | Embeddings and vector search over my notes | 9–10 |
| 📚 Answers with sources | RAG chatbot that cites the page and says "I don't know" when unsure | 11 |
| 🤖 AI agent | Autonomous n8n agent with memory and tools | 12–13 |
| 🚀 Production RAG | Persistent vector DB and NVIDIA NIM models | 14 |
| 🧭 Job scout (stretch) | Agent that finds remote roles and ranks them against my skills | 13+ |

## 🧠 How it grows

```mermaid
flowchart LR
    A[Day 1-3<br/>Foundations] --> B[Day 4-7<br/>Chains, memory, web app]
    B --> C[Day 8-11<br/>RAG over my notes]
    C --> D[Day 12-14<br/>n8n agents and NVIDIA NIMs]
    D --> E[Stretch<br/>Remote job scout]
```

## 📸 Demo

![StudyBuddy web app](daily/day07-app.png)

Run it: `pip install -r requirements.txt`, add your key to `.env`, then `streamlit run app.py`

## 📅 Progress tracker

| Day | Topic | Status | Notes |
|---|---|---|---|
| 1 | What is an AI agent? AI vs ML vs DL vs GenAI | ✅ Done | [day01.md](daily/day01.md) |
| 2 | Setup and first LLM call | ✅ Done | [day02.md](daily/day02.md) |
| 3 | Open and closed models | ✅ Done | [day03.md](daily/day03.md) |
| 4 | Prompt templates and chains | ✅ Done | [day04.md](daily/day04.md) |
| 5 | Structured output | ✅ Done | [day05.md](daily/day05.md) |
| 6 | A chatbot that remembers | ✅ Done | [day06.md](daily/day06.md) |
| 7 | Mini project: StudyBuddy v0.1 | ✅ Done | [day07.md](daily/day07.md) |
| 8 | Load and summarise documents | ✅ Done | [day08.md](daily/day08.md) |
| 9 | Splitting and embeddings | ✅ Done | [day09.md](daily/day09.md) |
| 10 | Vector stores and retrievers | ✅ Done | [day10.md](daily/day10.md) |
| 11 | RAG chatbot with sources | ✅ Done | [day11.md](daily/day11.md) |
| 12 | Intro to n8n | ✅ Done | [day12.md](daily/day12.md) |
| 13 | First AI agent in n8n | ✅ Done | [day13.md](daily/day13.md) |
| 14 | Production RAG with NVIDIA NIMs | ⬜ | |

## 🗂️ Repo structure

```
studybuddy-14days/
├── studybuddy/      core Python code (added day by day)
├── n8n/             exported n8n workflows (Days 12-14)
├── data/            public documents used for RAG
├── daily/           one learning note per day
├── app.py           Streamlit app (Day 7)
└── README.md
```

## 🛠️ Tech stack

Python · LangChain · Groq / Ollama · Streamlit · Chroma · n8n · Qdrant · NVIDIA NIM

## 🔐 A note on safety

No API keys are committed to this repo. Keys live in a local `.env` file that is git-ignored, and only `.env.example` (key names, no values) is shared.

## 👤 About me

**Shubham Jaiswal**: Data & BI Analyst (SQL, Power BI, Python, Snowflake)

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=flat&logo=linkedin)](https://www.linkedin.com/in/myselfshubhamjaiswal)
[![GitHub](https://img.shields.io/badge/GitHub-JaiswalAnalytics-181717?style=flat&logo=github)](https://github.com/JaiswalAnalytics)

---

<div align="center">

*Learning in public, one day at a time. ⭐ Star the repo to follow along.*

</div>
