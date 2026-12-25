from collections import Counter
from studybuddy.chains import make_quiz
from studybuddy.schemas import QuizQuestion, check_question, shuffle_options

# 1. Does my checker catch a deliberately broken question?
bad = QuizQuestion(
    question="Which join keeps every row from both tables?",
    options=["INNER JOIN", "LEFT JOIN", "FULL OUTER JOIN"],
    correct_index=7,
    explanation="test",
)
print("Broken question ->", check_question(bad))

# 2. Does shuffling keep the right answer attached to its text?
good = QuizQuestion(
    question="Which join keeps every row from both tables?",
    options=["INNER JOIN", "LEFT JOIN", "RIGHT JOIN", "FULL OUTER JOIN"],
    correct_index=3,
    explanation="test",
)
ok = all(
    (s := shuffle_options(good)).options[s.correct_index] == "FULL OUTER JOIN"
    for _ in range(200)
)
print("Shuffle keeps the correct answer in 200 tries:", ok)

# 3. Ten real questions: before and after shuffling
quiz = make_quiz("SQL joins", 10)
valid = [q for q in quiz.questions if not check_question(q)]
print(f"{len(quiz.questions)} questions, {len(quiz.questions) - len(valid)} failed the check")

before = Counter("ABCD"[q.correct_index] for q in valid)
after = Counter("ABCD"[shuffle_options(q).correct_index] for q in valid)
print("Positions before shuffle:", dict(sorted(before.items())))
print("Positions after shuffle: ", dict(sorted(after.items())))