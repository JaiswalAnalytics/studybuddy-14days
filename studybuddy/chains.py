from studybuddy.schemas import FlashcardSet, QuizSet
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from studybuddy.llm import get_llm

llm = get_llm()
parser = StrOutputParser()

LEVEL_RULES = {
    "school": "Use an everyday analogy. No code and no jargon.",
    "college": "Give a plain definition and one short example.",
    "professional": "Use precise wording, one short example, and one common pitfall.",
}


def add_rule(inputs: dict) -> dict:
    """Look up the rule for the chosen level and pass everything on."""
    return {**inputs, "rule": LEVEL_RULES[inputs["level"]]}


# Step 1: explain a topic at ONE chosen level
explain_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are StudyBuddy, a friendly tutor helping someone prepare for data "
     "analyst interviews. Explain the topic to a {level} learner in under "
     "120 words. Write one explanation only, at that level. Do not write "
     "versions for other levels and do not add headings.\n{rule}"),
    ("human", "Explain {topic}."),
])
explain_chain = RunnableLambda(add_rule) | explain_prompt | llm | parser

# Step 2: turn an explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points, "
    "each under 15 words:\n\n{text}"
)

# Two-step workflow: explain, then summarise into revision points
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | parser
)



# ---------- Day 5: structured output ----------

card_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are StudyBuddy, helping someone prepare for data analyst interviews. "
     "Make {n} flashcards. Each question should be something an interviewer "
     "might ask, and each answer one or two lines. Only include facts you are sure about."),
    ("human", "Topic: {topic}"),
])
card_maker = (
    card_prompt
    | llm.with_structured_output(FlashcardSet, method="json_schema", strict=True)
).with_retry(stop_after_attempt=3)


def make_flashcards(topic: str, n: int = 5) -> FlashcardSet:
    return card_maker.invoke({"topic": topic, "n": n})


quiz_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "You are StudyBuddy, helping someone prepare for data analyst interviews. "
     "Make {n} multiple-choice questions. Each has exactly 4 options and one "
     "correct answer. correct_index is the 0-based position of the correct option. "
     "Vary the position of the correct answer. Only use facts you are sure about."),
    ("human", "Topic: {topic}"),
])
quiz_maker = (
    quiz_prompt
    | llm.with_structured_output(QuizSet, method="json_schema", strict=True)
).with_retry(stop_after_attempt=3)


def make_quiz(topic: str, n: int = 3) -> QuizSet:
    return quiz_maker.invoke({"topic": topic, "n": n})





    # ---------- Day 8: summaries ----------

summary_prompt = ChatPromptTemplate.from_template(
    "Summarise this for a data analyst preparing for interviews, in 5 short "
    "bullets. Use only what is in the text.\n\n{text}"
)
summarise_chain = summary_prompt | llm | parser


def summarise_stuff(docs, limit=8000):
    text = "\n\n".join(d.page_content for d in docs)[:limit]
    return summarise_chain.invoke({"text": text})


def summarise_map_reduce(docs, limit=6000):
    pages = [{"text": d.page_content[:limit]} for d in docs if d.page_content.strip()]
    parts = summarise_chain.batch(pages, config={"max_concurrency": 2})
    return summarise_chain.invoke({"text": "\n\n".join(parts)})