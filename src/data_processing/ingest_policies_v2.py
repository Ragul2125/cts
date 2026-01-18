import os
from pypdf import PdfReader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.docstore.document import Document

# Configuration
PDF_DIR = "./" 
DB_DIR = "./chroma_db"

def ingest_documents():
    print("--- Starting RAG Ingestion (Windows Compatible) ---")
    
    documents = []
    pdf_files = [f for f in os.listdir(PDF_DIR) if f.endswith('.pdf')]
    
    for pdf_file in pdf_files:
        path = os.path.join(PDF_DIR, pdf_file)
        print(f"Loading: {pdf_file}")
        reader = PdfReader(path)
        
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
            
        # Create a Document object
        doc = Document(page_content=text, metadata={"source": pdf_file})
        documents.append(doc)
    
    print(f"Total Documents Loaded: {len(documents)}")

    # Split
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(documents)
    print(f"Total Chunks: {len(splits)}")

    # Store
    print("Embedding into ChromaDB...")
    embedding_fn = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    vectorstore = Chroma.from_documents(documents=splits, embedding=embedding_fn, persist_directory=DB_DIR)
    
    print("--- Success! Database Built. ---")

if __name__ == "__main__":
    ingest_documents()
