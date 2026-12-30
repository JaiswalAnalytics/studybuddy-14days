import re
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from studybuddy.kb import get_retriever
from studybuddy.llm import get_llm

DONT_KNOW = "I don't know from these notes."

rag_prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Answer only from the numbered context below, in under 60 words. Add no "
     "facts, terms, examples or code that are not written there. If it does "
     "not contain the answer, reply exactly: " + DONT_KNOW + " Otherwise, "
     "after each sentence put the number of the chunk that says it, like [2]."
     "\n\nContext:\n{context}"),
    ("human", "{question}"),
])


def source_of(doc):
    name = doc.metadata.get("source", "?").replace("\\", "/")
    page = doc.metadata.get("page_label")
    return f"{name} p.{page}" if page else name


retriever = get_retriever(k=4)
rag_chain = rag_prompt | get_llm(temperature=0) | StrOutputParser()


def ask_notes(question):
    """Return (answer with sources, sources that were retrieved)."""
    docs = retriever.invoke(question)
    context = "\n\n".join(f"[{i}]\n{d.page_content}" for i, d in enumerate(docs, 1))
    answer = rag_chain.invoke({"context": context, "question": question})
    if "I don't know" in answer.replace("’", "'"):
        answer = DONT_KNOW
    else:
        used = [int(n) for n in re.findall(r"\[(\d+)\]", answer)]
        cited = sorted({source_of(docs[n - 1]) for n in used if 0 < n <= len(docs)})
        answer += "\n\nSources: " + (", ".join(cited) or "none cited, check this answer")
    return answer, sorted({source_of(d) for d in docs})