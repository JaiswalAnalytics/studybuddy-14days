# Day 5: Structured output

![Day 5 challenge card](day05-card.png)

*Challenge card by Indian Data Club and Codebasics.*

## What I built
- `studybuddy/schemas.py`: Pydantic models `Flashcard`, `FlashcardSet`, `QuizQuestion` and `QuizSet`, plus `check_question()`, which checks a quiz question in code.
- `make_flashcards(topic)` and `make_quiz(topic)` in `chains.py`, using `with_structured_output()` in Groq's strict schema mode.
- `daily/day05_test.py`: five flashcards, a checked three-question quiz, and a scored terminal quiz.
- `daily/day05_extra.py`: tests of my checker and of shuffling.
- `daily/day05_reliability.py`: runs flashcard and quiz generation 5 times and counts successes.


## Results (topic: SQL joins)
- The flashcards came back as five clean question and answer pairs. My code gets `.question` and `.answer` fields and never has to split text.
- All generated quiz questions passed my checks (four options, correct index between 0 and 3, no duplicate options).
- I ran the quiz twice. The first time I scored 3/3. The second time I scored 2/3: I picked FULL OUTER JOIN on a question that described a LEFT JOIN. The model's answer and explanation were right, so that miss was mine, and it showed me a join difference I should revise. After fixing the structured output, I played the quiz a third time and scored 3/3.
- One flashcard said to avoid duplicate rows in a one-to-many join with `DISTINCT` or `GROUP BY`. That isn't wrong, but `DISTINCT` can hide a bad join, so I would explain it with more care in an interview.

## When it failed
`make_flashcards` crashed twice, in two different ways.

1. `Failed to parse tool call arguments as JSON`: the model wrote broken JSON, with a flashcard that had a question but no answer. I added `.with_retry(stop_after_attempt=3)` to both generators.
2. After the retry was in, it failed again with `attempted to call tool 'flashcardSet' which was not in request.tools`. The model wrote the tool name with a lowercase f and split one card into two broken pieces.

My code was fine both times. A retry helps with a one-off slip, but not with a method that fails often. By default, `with_structured_output()` makes the model write a tool call by hand. Groq also has a mode that constrains the output to my schema, so I switched to `method="json_schema", strict=True` (supported on `gpt-oss-20b`) and kept the retry as a safety net.

After the switch, my next run worked. I then ran generation 5 times in a row and all 5 succeeded. That's a small sample, and a run that succeeds on a retry still counts as OK, so I'd call it much more reliable, not proven.

One quiz question was also ambiguous: it asked which join fills the missing side with NULLs, but LEFT and RIGHT JOIN do that too. The structure passed my checks, but the question was still weak.

## Extra test: does my checker work, and where do the answers land?
I made a question on purpose with 3 options and `correct_index=7`. My checker reported both problems. Then I generated 10 questions twice, and none failed the check either time.

The position of the correct answer varied between runs. Run 1: A=1, B=5, C=1, D=3. Run 2: A=3, B=3, C=2, D=2. So the first run's uneven spread was probably chance, not a habit of the model. Ten questions is too few to conclude anything.

I added `shuffle_options()`, which moves the options around and updates `correct_index`. A test of 200 shuffles confirmed the right answer always stays attached to its text. Shuffling is random, not even: after shuffling run 2, the counts were A=1, B=4, C=0, D=5. For an even spread I added `place_answer()`, which moves the correct option to a chosen position. A quick test showed it puts the answer in each position from 0 to 3 and keeps the other options in order.

## Structure is not truth
A model can return perfectly shaped data with a wrong value inside. My checker catches wrong shapes, such as an index outside 0-3, but it can't tell whether an answer is correct. Facts still need checking against a reliable source.

## Project task
Added `schemas.py` and the two generators, `make_flashcards()` and `make_quiz()`, with a checker and two helper functions for the order of the options.
