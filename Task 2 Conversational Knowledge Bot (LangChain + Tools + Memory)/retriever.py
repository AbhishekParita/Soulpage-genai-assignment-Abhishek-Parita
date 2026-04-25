from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
documents = [
    "OpenAI is an AI research company. CEO is Sam Altman. He studied at Stanford University.",
    "Tesla is led by Elon Musk and focuses on electric vehicles.",
    "Google was founded by Larry Page and Sergey Brin."
]

def create_retriever():
    splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_overlap=10)
    docs = splitter.create_documents(documents)

    # Use a lightweight embedding model perfect for low-spec PCs
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = FAISS.from_documents(docs, embeddings)

    return vectorstore.as_retriever()