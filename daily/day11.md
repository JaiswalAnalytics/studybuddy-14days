# Day 11: RAG chatbot with sources

![Day 11 challenge card](day11-card.png)

*Challenge card by Indian Data Club and Codebasics.*

`studybuddy/rag.py` retrieves 4 chunks and answers only from them. This is StudyBuddy v0.2.

## Test: five answerable questions, two unanswerable
![RAG answers](day11-rag-answers.png)
The five answers were correct and cited the right source. Both outside questions got "I don't know from these notes."

## A bug I fixed
In my first run, the RANK answer was right but cited a star schema PDF page, when it came from my SQL notes. One answer also added SQL code that was not in my notes. I fixed it by having the model cite chunk numbers, with code turning them into file names, and by telling it to add nothing that isn't written there.
