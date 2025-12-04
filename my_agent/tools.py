# my_agent/tools.py
import os
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_google_community import BigQueryVectorStore
from langchain.chains import RetrievalQA
from dotenv import load_dotenv

load_dotenv()

# Global variable to cache the chain so we don't reconnect every single time
_rag_chain = None

def get_chain():
    global _rag_chain
    if _rag_chain:
        return _rag_chain

    print("🔌 Connecting to BigQuery Knowledge Base...")
    
    # 1. Setup Embeddings
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/text-embedding-004",
        google_api_key=os.getenv("GEMINI_API_KEY")
    )

    # 2. Connect to BigQuery
    store = BigQueryVectorStore(
        project_id=os.getenv("PROJECT_ID"),
        dataset_name=os.getenv("DATASET_ID"),
        table_name=os.getenv("TABLE_ID"),
        location="US",
        embedding=embeddings,
    )

    # 3. Setup Model
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite", 
        google_api_key=os.getenv("GEMINI_API_KEY"),
        temperature=0.3
    )

    # 4. Build Chain
    retriever = store.as_retriever(search_kwargs={"k": 3})
    _rag_chain = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever)
    return _rag_chain

def lookup_knowledge_base(question: str) -> str:
    """
    Use this tool to answer questions about the UPI Transaction Process or any PDF data.
    Input: A specific question string.
    Output: The answer derived strictly from the knowledge base.
    """
    try:
        chain = get_chain()
        result = chain.invoke({"query": question})
        return result['result']
    except Exception as e:
        return f"Error retrieving information: {str(e)}"