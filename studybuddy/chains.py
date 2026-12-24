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