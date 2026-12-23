# Day 3 results


## Prompt 1: What is generative AI? Answer in one line.

### groq large (gpt-oss-120b) (1.3s)
Generative AI is a type of artificial intelligence that creates new content—such as text, images, audio, or code—by learning patterns from existing data.

Quality (1-5): 5

### groq small (gpt-oss-20b) (0.7s)
Generative AI is a type of artificial intelligence that learns patterns from existing data to create new, original content—such as text, images, music, or code—without explicit programming for each output.

Quality (1-5): 5

### local (llama3.2:1b) (5.4s)
Generative AI refers to a class of artificial intelligence (AI) models that can create new, original content, such as text, images, music, and videos, by generating new data based on patterns and structures learned from existing data.

Quality (1-5): 4


## Prompt 2: Explain the difference between SQL WHERE and HAVING in 3 lines.

### groq large (gpt-oss-120b) (0.8s)
- **WHERE** filters rows before any grouping or aggregation takes place.  
- **HAVING** filters groups after `GROUP BY` has been applied, using aggregate results.  
- Use WHERE for column‑level conditions, HAVING for conditions on aggregated values.

Quality (1-5): 5

### groq small (gpt-oss-20b) (0.6s)
1. **WHERE** filters individual rows before any aggregation occurs.  
2. **HAVING** filters groups after aggregation, allowing conditions on aggregate functions.  
3. Consequently, WHERE cannot reference aggregates, whereas HAVING can.

Quality (1-5): 5

### local (llama3.2:1b) (3.7s)
SQL WHERE clause is used to filter rows based on a condition, while SQL HAVING clause is used to filter groups of rows based on a condition.

Quality (1-5): 3


## Prompt 3: Write a 2-line interview answer to 'Tell me about yourself' for a fresher data analyst.

### groq large (gpt-oss-120b) (0.7s)
I’m a recent Statistics graduate with hands‑on experience in Python, SQL, and Tableau, turning coursework data into actionable dashboards.  
I’m eager to apply my analytical mindset and passion for data‑driven storytelling to help your team solve real‑world problems.

Quality (1-5): 3

### groq small (gpt-oss-20b) (0.4s)
I recently graduated with a B.S. in Statistics and completed a data‑analytics internship where I used Python, SQL, and Tableau to clean, model, and visualize complex datasets.  
I’m passionate about turning raw data into actionable insights and eager to bring my analytical skills and curiosity to your team.

Quality (1-5): 3

### local (llama3.2:1b) (6.8s)
Here's a possible 2-line interview answer to 'Tell me about yourself' for a fresher data analyst:

"I'm a detail-oriented and analytical individual with a strong foundation in statistics and data visualization, with a passion for extracting insights from complex data sets and communicating findings effectively to both technical and non-technical stakeholders."

Quality (1-5): 2






## Why I scored it this way
- Prompt 2: the cloud models explained that WHERE can't use aggregates. The local one didn't, and it ignored "3 lines".
- Prompt 3: every model made up a statistics degree and a Tableau background. None of it is true for me, so none of them is good enough to say in an interview.