import random

from studybuddy.chains import make_flashcards, make_quiz
from studybuddy.schemas import check_question, place_answer

TOPIC = "SQL joins"

# Part 1: five flashcards
cards = make_flashcards(TOPIC, 5)
print(f"\n=== {len(cards.cards)} flashcards on {cards.topic} ===")
for i, c in enumerate(cards.cards, 1):
    print(f"\n{i}. Q: {c.question}\n   A: {c.answer}")

# Part 2: three quiz questions, checked in code
quiz = make_quiz(TOPIC, 3)
valid = []
print("\n=== checking the quiz ===")
for i, q in enumerate(quiz.questions, 1):
    problems = check_question(q)
    print(f"Question {i}: {'OK' if not problems else 'PROBLEM: ' + '; '.join(problems)}")
    if not problems:
        valid.append(q)

# Spread the correct answers: each question gets a different position
positions = random.sample(range(4), k=min(len(valid), 4))
valid = [place_answer(q, p) for q, p in zip(valid, positions)]

# Part 3: a scored terminal quiz
print("\n=== quiz time ===")
score = 0
for i, q in enumerate(valid, 1):
    print(f"\nQ{i}. {q.question}")
    for letter, option in zip("ABCD", q.options):
        print(f"   {letter}) {option}")
    answer = input("Your answer (A-D): ").strip().upper()
    if answer == "ABCD"[q.correct_index]:
        score += 1
        print("Correct!")
    else:
        print(f"Not quite. The answer was {'ABCD'[q.correct_index]}.")
    print("Why:", q.explanation)

print(f"\nScore: {score}/{len(valid)}")