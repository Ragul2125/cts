import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Configuration
PDF_DIR = "./"  # Root where PDFs are
DB_DIR = "./chroma_db"

def ingest_documents():
    print("--- Starting RAG Ingestion ---")
    
    # 1. Load PDFs
    documents = []
    pdf_files = [f for f in os.listdir(PDF_DIR) if f.endswith('.pdf')]
    
    for pdf in pdf_files:
        print(f"Loading: {pdf}")
        loader = PyPDFLoader(os.path.join(PDF_DIR, pdf))
        docs = loader.load()
        # Add metadata to identify WHICH policy this is
        for doc in docs:
            doc.metadata["source_policy"] = pdf
        documents.extend(docs)
    
    print(f"Total Pages Loaded: {len(documents)}")

    # 2. Split Text (Chunks)
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )
    splits = text_splitter.split_documents(documents)
    print(f"Total Chunks Created: {len(splits)}")

    # 3. Embed & Store
    print("Embedding and Storing into ChromaDB (This may take a moment)...")
    embedding_fn = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    
    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embedding_fn,
        persist_directory=DB_DIR
    )
    
    print(f"--- Ingestion Complete. DB saved to {DB_DIR} ---")

if __name__ == "__main__":
    ingest_documents()
