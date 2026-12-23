import os
from dotenv import load_dotenv

load_dotenv()

GROQ_MODEL = "openai/gpt-oss-20b"
OLLAMA_MODEL = "llama3.2:1b"


def get_llm(temperature: float = 0.3, provider: str | None = None,
            model: str | None = None, reasoning_effort: str | None = "low"):
    """Return the chat model StudyBuddy uses everywhere.

    The provider comes from LLM_PROVIDER in .env ("groq" or "ollama").
    """
    provider = (provider or os.getenv("LLM_PROVIDER", "groq")).lower()

    if provider == "groq":
        from langchain_groq import ChatGroq
        kwargs = {}
        if reasoning_effort:
            kwargs["reasoning_effort"] = reasoning_effort
        return ChatGroq(model=model or GROQ_MODEL, temperature=temperature, **kwargs)

    if provider == "ollama":
        from langchain_ollama import ChatOllama
        return ChatOllama(model=model or OLLAMA_MODEL, temperature=temperature)

    raise ValueError(f"Unknown LLM_PROVIDER '{provider}'. Use 'groq' or 'ollama'.")