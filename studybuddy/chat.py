from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from studybuddy.llm import get_llm

PERSONA = (
    "You are StudyBuddy, a friendly study partner helping someone prepare for "
    "data analyst interviews (SQL, Power BI, Python). Be encouraging and keep "
    "answers under 100 words unless asked for more. When you explain a concept, "
    "end with one short check-your-understanding question. If you are not sure "
    "about a fact, say so instead of guessing."
)


def new_history() -> list:
    """A fresh conversation: just the persona."""
    return [SystemMessage(PERSONA)]


def trim_history(history: list, keep_last: int = 10) -> list:
    """Keep the system message plus only the last `keep_last` messages."""
    if keep_last <= 0:
        return [history[0]]
    return [history[0]] + history[1:][-keep_last:]


def chat(history: list, user_text: str, keep_last: int = 10):
    """Send one message. Returns (reply_text, updated_history)."""
    llm = get_llm()
    history = history + [HumanMessage(user_text)]
    reply = llm.invoke(history)            # the model sees the WHOLE history
    history = history + [AIMessage(reply.content)]
    return reply.content, trim_history(history, keep_last)