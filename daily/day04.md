# Day 4: Prompt templates and my first chain

![Day 4 challenge card](day04-card.png)

*Challenge card by Indian Data Club and Codebasics.*

## What I built
`studybuddy/chains.py` with two chains:
- `explain_chain`: explains a topic at a chosen level (school, college or professional).
- `study_chain`: a two-step workflow. Step 1 explains the topic, step 2 turns the explanation into exactly 3 revision bullets.

I ran `study_chain.batch()` on three interview topics: SQL window functions, star schema and DAX CALCULATE. The three results came back in the same order as the topics.

## A bug I hit
My first template listed the rules for all three levels inside the system prompt, so the model wrote an answer for every level every time, well over the word limit. I fixed it by looking up only the rule for the chosen level in code (`LEVEL_RULES`) and passing just that one to the template. If a variable should change the answer, the template has to say exactly how.

## Levels now differ
- **School:** classroom analogy, no code.
- **Professional:** precise wording, one example, and a pitfall.

## Checking the answers
The model's answers are fluent, but some details need checking:
- The professional answer said `OVER` "requires" `PARTITION BY` and `ORDER BY`. Only `OVER` is required. Both clauses are optional.
- An earlier run gave a star schema pitfall of "over-denormalizing dimensions". I believe that's backwards, since star schema dimensions are denormalized on purpose, and the usual pitfall is over-normalizing into a snowflake schema. I want to confirm that in Microsoft's Power BI star schema guidance.

## Workflow vs agent
In a workflow I decide the steps and their order in code, and in an agent the model decides which step to take next.

## Project task
Added `chains.py` with `explain_chain` and `study_chain`. The level rules live in the code, not in the calling script.
