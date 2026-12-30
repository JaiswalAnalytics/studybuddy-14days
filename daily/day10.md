# Day 10: Vector stores and retrievers

![Day 10 challenge card](day10-card.png)

*Challenge card by Indian Data Club and Codebasics.*

## What I built
`build_index()` and `get_retriever()` in `studybuddy/kb.py`. My SQL notes and a star schema PDF are split into 14 chunks and stored in Chroma on disk, so they are embedded only once.

## Five questions (2 results each)
| Question | Right chunk in results? |
|---|---|
| Difference between RANK and DENSE_RANK | No |
| Why can't I filter a window function in WHERE? | Yes (my notes) |
| What does a fact table store? | Yes (PDF page 1) |
| When should a schema be snowflaked? | Yes (PDF page 2) |
| Employees and their managers in one table | Yes (my notes) |

For the missed question, my notes chunk ranked 3rd, so k=2 left it out. My retriever uses k=4, which includes it.

## k=2 vs k=6, and MMR
k=6 gave more context and more noise than k=2. MMR added variety, including a reference-links chunk that didn't help.