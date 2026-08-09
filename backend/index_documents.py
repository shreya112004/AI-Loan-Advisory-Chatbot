from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import os

documents = []

for file in os.listdir("../data"):
    if file.endswith(".pdf"):
        loader = PyPDFLoader(f"../data/{file}")
        documents.extend(loader.load())

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.split_documents(documents)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-MiniLM-L3-v2"
)

db = FAISS.from_documents(docs, embeddings)
db.save_local("loan_vector_db")

print("Vector database created successfully!")