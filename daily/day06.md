# Day 6: A chatbot that remembers

![Day 6 challenge card](day06-card.png)

*Challenge card by Indian Data Club and Codebasics.*

## What I built
- `studybuddy/chat.py` with a persona (`PERSONA`), `new_history()`, `trim_history()` and `chat()`.
- `daily/day06_chat.py`: a terminal chat loop. `python -m daily.day06_chat 4` keeps only the last 4 messages.

The persona: friendly, encouraging, answers under 100 words, ends explanations with a check-your-understanding question, and says so when it isn't sure.

## Why history has to be sent every time
An LLM remembers nothing between calls. The model only "knows" what is in the messages I send. So I keep the list of messages in my code and send the whole list on every turn.

## The test
I told it my name and interview date in message 1, asked two study questions, then asked in message 4: "What is my name and when is my interview?"

| | Keep last 10 | Keep last 4 |
|---|---|---|
| Answer to message 4 | Correct: my name and the date | "I don't have access to personal details" |
| History after each turn | 3, 5, 7, 9 messages | 3, 5, 5, 5 messages |
| Characters after each turn | 577, 988, 1443, 1557 | 735, 1152, 1200, 967 |

Each turn adds two messages, so keeping the last 4 holds only the last two turns. By the code, message 1 was cut after message 3. I only asked at message 4, so I know it had forgotten by then, but I didn't test message 3.

Without trimming, the history grows every turn and the whole list is resent each time, so calls get slower and more expensive. With trimming the cost stops growing, but it forgets what was cut. When it forgot, it said it didn't have the information and didn't invent a name.

## A wrong fact
In one run, the star schema answer said the fact table's primary key links to each dimension's foreign key. That is backwards: the fact table holds foreign keys that point to the dimensions' primary keys. The second run, same question, got it right.

## Project task
Added `chat.py` with the persona, history trimming and a `chat()` function.