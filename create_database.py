import os
import sys
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_google_community import BigQueryVectorStore
from dotenv import load_dotenv

# 1. Load environment variables
load_dotenv()

# --- CONFIGURATION (Loaded from .env) ---
FILE_PATH = os.getenv("PDF_FILENAME")
PROJECT_ID = os.getenv("PROJECT_ID")
DATASET = os.getenv("DATASET_ID")
TABLE = os.getenv("TABLE_ID")
API_KEY = os.getenv("GEMINI_API_KEY")

def ingest_data():
    # Safety Check: Ensure variables are loaded
    if not all([FILE_PATH, PROJECT_ID, DATASET, TABLE, API_KEY]):
        print("❌ Error: One or more .env variables are missing.")
        print(f"DEBUG: File={FILE_PATH}, Project={PROJECT_ID}, Dataset={DATASET}, Table={TABLE}")
        return

    # 2. Check if PDF exists
    if not os.path.exists(FILE_PATH):
        print(f"❌ Error: File '{FILE_PATH}' not found in the current folder.")
        return

    print(f"📖 Loading {FILE_PATH}...")
    try:
        loader = PyPDFLoader(FILE_PATH)
        documents = loader.load()
    except Exception as e:
        print(f"❌ Error loading PDF: {e}")
        return

    # 3. Split Text (Chunking)
    print("🔪 Splitting text...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=100
    )
    docs = text_splitter.split_documents(documents)
    print(f"   Created {len(docs)} chunks.")

    # 4. Initialize Embeddings
    print("🧠 Initializing Gemini Embeddings...")
    embedding_model = GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004",
        google_api_key=API_KEY
    )

    # 5. Upload to BigQuery
    print(f"🚀 Uploading to BigQuery table '{PROJECT_ID}.{DATASET}.{TABLE}'...")
    
    try:
        store = BigQueryVectorStore(
            project_id=PROJECT_ID,
            dataset_name=DATASET,
            table_name=TABLE,
            location="US",
            embedding=embedding_model,
        )
        
        store.add_documents(docs)
        print("✅ Ingestion Complete! Your knowledge base is ready.")
        
    except Exception as e:
        print(f"❌ BigQuery Error: {e}")

if __name__ == "__main__":
    ingest_data()