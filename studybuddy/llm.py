from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

DEFAULT_MODEL = "openai/gpt-oss-20b"


def get_llm(temperature: float = 0.3, model: str = DEFAULT_MODEL):
    """Return the chat model StudyBuddy uses everywhere."""
    return ChatGroq(model=model, temperature=temperature)