import streamlit as st

from studybuddy.chains import make_flashcards, study_chain, summarise_map_reduce
from studybuddy.chat import chat, new_history
from studybuddy.loaders import load_all
from studybuddy.rag import ask_notes

st.set_page_config(page_title="StudyBuddy", page_icon="🎓")

# Streamlit reruns this file on every click, so anything we want to keep
# has to live in st.session_state.
if "history" not in st.session_state:
    st.session_state.history = new_history()  # what the model sees (trimmed)
    st.session_state.shown = []               # what you see (everything)
    st.session_state.result = None            # last Explain or Flashcards output

with st.sidebar:
    st.header("Study a topic")
    topic = st.text_input("Topic", placeholder="SQL window functions").strip()
    level = st.selectbox("Level", ["school", "college", "professional"], index=1)
    explain = st.button("Explain", use_container_width=True)
    flashcards = st.button("Flashcards", use_container_width=True)
    summarise = st.button("Summarise my notes", use_container_width=True)
    st.divider()
    if st.button("Clear everything", use_container_width=True):
        st.session_state.clear()
        st.rerun()

st.title("🎓 StudyBuddy")
st.caption("Interview prep for data and BI analyst roles. Check facts before you rely on them.")

if (explain or flashcards) and not topic:
    st.warning("Type a topic in the sidebar first.")
elif explain:
    try:
        with st.spinner("Explaining..."):
            points = study_chain.invoke({"topic": topic, "level": level})
        st.session_state.result = ("explain", topic, points)
    except Exception as error:
        st.error(f"Could not explain that. Try again. ({type(error).__name__})")
elif flashcards:
    try:
        with st.spinner("Making flashcards..."):
            cards = make_flashcards(topic, 5)
        st.session_state.result = ("cards", topic, cards)
    except Exception as error:
        st.error(f"Could not make flashcards. Try again. ({type(error).__name__})")

if summarise:
    try:
        with st.spinner("Reading your notes..."):
            st.session_state.notes = summarise_map_reduce(load_all("data"))
    except Exception as error:
        st.error(f"Could not summarise. Try again. ({type(error).__name__})")

if "notes" in st.session_state:
    st.subheader("Summary of my notes")
    st.markdown(st.session_state.notes)
    st.divider()

if st.session_state.result:
    kind, name, data = st.session_state.result
    if kind == "explain":
        st.subheader(f"Revision points: {name}")
        st.markdown(data)
    else:
        st.subheader(f"Flashcards: {name}")
        for card in data.cards:
            with st.expander(card.question):
                st.write(card.answer)
    st.divider()

st.subheader("Ask my notes")
question = st.text_input("Question about my notes")
if st.button("Ask") and question:
    with st.spinner("Searching your notes..."):
        st.session_state.rag = ask_notes(question)

if "rag" in st.session_state:
    answer, retrieved = st.session_state.rag
    st.markdown(answer)
    with st.expander("Retrieved passages' sources"):
        st.write(retrieved)

for message in st.session_state.shown:
    st.chat_message(message["role"]).markdown(message["content"])

if prompt := st.chat_input("Ask StudyBuddy anything"):
    st.chat_message("user").markdown(prompt)
    try:
        with st.spinner("Thinking..."):
            reply, st.session_state.history = chat(st.session_state.history, prompt)
        st.chat_message("assistant").markdown(reply)
        st.session_state.shown.append({"role": "user", "content": prompt})
        st.session_state.shown.append({"role": "assistant", "content": reply})
    except Exception as error:
        st.error(f"No reply this time. Send it again. ({type(error).__name__})")