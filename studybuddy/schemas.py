from pydantic import BaseModel, Field
import random


class Flashcard(BaseModel):
    question: str = Field(description="A short question an interviewer might ask")
    answer: str = Field(description="A clear answer in one or two lines")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]


class QuizQuestion(BaseModel):
    question: str = Field(description="One multiple-choice question")
    options: list[str] = Field(description="Exactly 4 answer options")
    correct_index: int = Field(description="Position (0 to 3) of the correct option in options")
    explanation: str = Field(description="One or two lines on why that option is correct")


class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]


def check_question(q: QuizQuestion) -> list[str]:
    """Return a list of problems with a quiz question (empty list = looks fine)."""
    problems = []
    if len(q.options) != 4:
        problems.append(f"has {len(q.options)} options instead of 4")
    if not 0 <= q.correct_index <= 3:
        problems.append(f"correct_index {q.correct_index} is outside 0-3")
    elif q.correct_index >= len(q.options):
        problems.append("correct_index points past the end of the options")
    if len(set(q.options)) != len(q.options):
        problems.append("two options are identical")
    return problems






def shuffle_options(q: QuizQuestion) -> QuizQuestion:
    """Shuffle the options and update correct_index to match.
    Only call this on questions that passed check_question()."""
    correct = q.options[q.correct_index]
    options = q.options[:]
    random.shuffle(options)
    return q.model_copy(update={"options": options, "correct_index": options.index(correct)})

def place_answer(q: QuizQuestion, position: int) -> QuizQuestion:
    """Move the correct option to a chosen position (0-3), keeping the rest in order."""
    correct = q.options[q.correct_index]
    others = [o for i, o in enumerate(q.options) if i != q.correct_index]
    options = others[:position] + [correct] + others[position:]
    return q.model_copy(update={"options": options, "correct_index": position})