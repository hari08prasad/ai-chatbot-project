from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.embeddings import FakeEmbeddings


def load_vectorstore():

    loader = PyPDFLoader("documents/knowledge.pdf")
    docs = loader.load()

    splitter = CharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    documents = splitter.split_documents(docs)

    embeddings = FakeEmbeddings(size=768)

    vectorstore = FAISS.from_documents(documents, embeddings)

    return vectorstore