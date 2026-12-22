from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

QUESTION = "Explain what an API is."

personas = {
    "patient teacher": "You are a patient teacher for absolute beginners. Keep it under 60 words.",
    "strict examiner": "You are a strict examiner. Be precise and formal. Keep it under 60 words.",
    "cricket friend": "You are a friend who explains everything with cricket examples. Keep it under 60 words.",
}

# Part 1: same question, three system messages
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.5)
for name, system in personas.items():
    reply = llm.invoke([("system", system), ("human", QUESTION)])
    print(f"\n--- {name} ---\n{reply.content}")

# Part 2: temperature 0 vs 1, each asked twice
system = personas["cricket friend"]
for temp in (0, 1):
    model = ChatGroq(model="openai/gpt-oss-20b", temperature=temp)
    for run in (1, 2):
        reply = model.invoke([("system", system), ("human", QUESTION)])
        print(f"\n--- temperature {temp}, run {run} ---\n{reply.content}")