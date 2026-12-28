# Day 8: Load and summarise documents
![Day 8 challenge card](day08-card.png)

*Challenge card by Indian Data Club and Codebasics.*

![Summary of my notes](day08-summary.png)

## What I loaded
A PDF (4 documents, one per page), a text file of my SQL notes (1) and a web page (1).

## Stuff vs map-reduce
Stuff on the web page took 0.9s with one call, but read only the first 8,000 of 44,459 characters. Map-reduce on the PDF took 1.6s with 5 calls and read all 4 pages. They summarised different documents, so this isn't a like-for-like test. Map-reduce was more complete for its document, and stuff was faster.

## Something to check
The PDF summary called an accumulating snapshot "aggregated point-in-time". Kimball describes a row updated as a process passes its milestones.

## Source
`data/star_schema.pdf` is from Wikipedia's "Star schema" article (CC BY-SA).
