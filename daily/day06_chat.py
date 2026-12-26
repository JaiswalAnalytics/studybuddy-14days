import sys
from studybuddy.chat import chat, new_history

# Usage: python -m daily.day06_chat       (remember the last 10 messages)
#        python -m daily.day06_chat 4     (remember the last 4 messages)
keep_last = int(sys.argv[1]) if len(sys.argv) > 1 else 10

history = new_history()
print(f"StudyBuddy is ready. It keeps the last {keep_last} messages. Type quit to leave.")

while True:
    text = input("\nYou: ").strip()
    if text.lower() in {"quit", "exit"}:
        break
    if not text:
        continue
    reply, history = chat(history, text, keep_last)
    size = sum(len(m.content) for m in history)
    print(f"StudyBuddy: {reply}")
    print(f"   [history: {len(history)} messages, about {size} characters]")