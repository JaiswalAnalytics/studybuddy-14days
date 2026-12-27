# Day 7: StudyBuddy web app (v0.1)

![Day 7 challenge card](day07-card.png)

*Challenge card by Indian Data Club and Codebasics.*

![StudyBuddy web app](day07-app.png)
![Chat memory test](day07-chat-memory.png)

## What it does
A Streamlit app (`app.py`, written with help from an AI assistant) with a chat that uses my Day 6 persona and history, and a sidebar with Explain and Flashcards. Topic: data and BI analyst interview prep.

Run it with `streamlit run app.py --server.address localhost`.

## What I tested
- Explain and Flashcards on "star schema" both worked.
- Chat remembered my name across three separate messages.

## What went wrong
- My first memory test put all three questions in one message, so it proved nothing. I redid it as three messages.
- One revision point said "one-to-one rows" where the dimension-to-fact relationship is one-to-many.