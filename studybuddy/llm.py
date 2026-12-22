from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

DEFAULT_MODEL = "openai/gpt-oss-20b"


def get_llm(temperature: float = 0.3, model: str = DEFAULT_MODEL,
            reasoning_effort: str | None = "low"):
    """Return the chat model StudyBuddy uses everywhere.

    reasoning_effort: "low", "medium", "high", or None to leave the model default.
    """
    kwargs = {}
    if reasoning_effort:
        kwargs["reasoning_effort"] = reasoning_effort
    return ChatGroq(model=model, temperature=temperature, **kwargs)