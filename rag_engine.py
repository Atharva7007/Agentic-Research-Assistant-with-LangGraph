import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Load environment variables
load_dotenv()

def build_vector_store(pdf_path):
    """
    Ingests a PDF file and builds a local vector store.
    """
    print("--- 1. Loading PDF ---")
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    print("--- 2. Splitting Text ---")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000, 
        chunk_overlap=200
    )
    splits = text_splitter.split_documents(docs)

    print("--- 3. Creating Embeddings & Vector Store ---")
    # CHANGED: This runs locally. No API calls. No Rate Limits.
    # "all-MiniLM-L6-v2" is a standard, fast, and lightweight model.
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

    # Create the database (Chroma)
    vectorstore = Chroma.from_documents(
        documents=splits, 
        embedding=embeddings,
        collection_name="rag_collection"
    )
    
    return vectorstore.as_retriever()

# --- Quick Test (Optional) ---
if __name__ == "__main__":
    # To test this file alone, uncomment lines below and provide a dummy PDF path
    ret = build_vector_store("Deep Compression.pdf")
    print("Vector Store built successfully!")
    pass