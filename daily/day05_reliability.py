from studybuddy.chains import make_flashcards, make_quiz

RUNS = 5
fails = 0
for i in range(1, RUNS + 1):
    try:
        make_flashcards("SQL joins", 5)
        make_quiz("SQL joins", 3)
        print(f"run {i}: ok")
    except Exception as e:
        fails += 1
        print(f"run {i}: FAILED - {type(e).__name__}")
print(f"{RUNS - fails}/{RUNS} runs succeeded")