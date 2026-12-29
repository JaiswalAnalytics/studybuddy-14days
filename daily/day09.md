# Day 9: Splitting and embeddings

![Day 9 challenge card](day09-card.png)

*Challenge card by Indian Data Club and Codebasics.*

![Similarity scores](day09-similarity.png)

## Chunking
| Chunk size | Chunks | Not ending in . ! ? |
|---|---|---|
| 300 | 43 | 30 |
| 1000 | 14 | 10 |
| 2000 | 8 | 7 |

The last column is only a rough sign of cut sentences, since headings and PDF lines often have no full stop.

I chose 1000 with 200 overlap: the chunks keep more context than at 300, and at 2000 the embedding model would ignore much of each one.

## Surprising pair
"Join us at the left side of the table for dinner" scored 0.45 against "A LEFT JOIN keeps every row from the left table". The sentence with the same meaning scored 0.38. Shared words can outweigh meaning with this small model.