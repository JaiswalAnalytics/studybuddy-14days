from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()  # reads GROQ_API_KEY from .env

QUESTION = "Explain what an API is in 2 sentences."

# 1. No cap: how many tokens does it naturally use?
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.3)
reply = llm.invoke(QUESTION)
print("--- no cap ---")
print("finish_reason:", reply.response_metadata.get("finish_reason"))
print("usage:", reply.usage_metadata)

# 2. Low reasoning effort with a cap
for effort in ("low", "medium"):
    llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.3,
                   max_tokens=500, reasoning_effort=effort)
    reply = llm.invoke(QUESTION)
    print(f"\n--- reasoning_effort={effort}, max_tokens=500 ---")
    print("finish_reason:", reply.response_metadata.get("finish_reason"))
    print("reply length (characters):", len(reply.content))
    print("usage:", reply.usage_metadata)