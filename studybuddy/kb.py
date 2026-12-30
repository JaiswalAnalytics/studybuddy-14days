from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


def split_docs(docs, chunk_size=1000, chunk_overlap=200):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )
    return splitter.split_documents(docs)


def get_embeddings():
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)




from langchain_chroma import Chroma
from studybuddy.loaders import load_all

CHROMA_DIR = "./chroma_db"


def build_index():
    """Open the store. Add the documents only if it is empty."""
    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=CHROMA_DIR,
    )
    if not store.get(limit=1)["ids"]:
        store.add_documents(split_docs(load_all("data")))
    return store


def get_retriever(k=4, search_type="similarity"):
    return build_index().as_retriever(search_type=search_type, search_kwargs={"k": k})