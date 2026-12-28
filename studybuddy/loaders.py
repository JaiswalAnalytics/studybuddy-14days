import os
from pathlib import Path

os.environ.setdefault("USER_AGENT", "StudyBuddy/0.1 (learning project)")

from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader


def load_pdf(path):
    return PyPDFLoader(str(path)).load()       # one Document per page


def load_text(path):
    return TextLoader(str(path), encoding="utf-8").load()


def load_web(url):
    return WebBaseLoader(url).load()


def load_all(folder="data"):
    """Load every PDF and text file in a folder."""
    docs = []
    for path in sorted(Path(folder).iterdir()):
        if path.suffix.lower() == ".pdf":
            docs += load_pdf(path)
        elif path.suffix.lower() == ".txt":
            docs += load_text(path)
    return docs