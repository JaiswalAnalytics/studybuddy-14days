from studybuddy.chains import explain_chain, study_chain

# 1. Do the levels differ now?
for level in ("school", "professional"):
    print(f"\n--- {level} ---")
    print(explain_chain.invoke({"level": level, "topic": "SQL window functions"}))

# 2. Two-step workflow on three topics at once
topics = [
    {"level": "college", "topic": t}
    for t in ("SQL window functions", "star schema", "DAX CALCULATE")
]
print("\n=== study_chain.batch ===")
for topic, result in zip(topics, study_chain.batch(topics)):
    print(f"\n[{topic['topic']}]\n{result}")