# 🤖 End-to-End RAG Chatbot

A powerful Retrieval-Augmented Generation (RAG) chatbot built with **Google Gemini**, **LangChain**, and **BigQuery Vector Search**. This agent is designed to answer questions based on your custom PDF documents (e.g., UPI Transaction Processes, Financial Reports).

## 🌟 Features

- **End-to-End RAG Pipeline**: From PDF ingestion to intelligent retrieval.
- **Google Gemini 2.5 Flash Lite**: Uses the latest efficient model for reasoning and generation.
- **BigQuery Vector Search**: Scalable and fast vector storage for your knowledge base.
- **Agentic Workflow**: Built with the Google Gen AI SDK (`google.adk`) for seamless agent integration.

## 📂 Project Structure

- **`create_database.py`** (Ingestion):
  - Loads your PDF.
  - Splits text into chunks.
  - Generates embeddings using `text-embedding-004`.
  - Uploads everything to BigQuery.
  
- **`my_agent/tools.py`** (Retrieval):
  - Connects to the BigQuery knowledge base.
  - Performs semantic search to find relevant context for user queries.

- **`my_agent/agent.py`** (The Brain):
  - Defines the `finance_bot` agent.
  - Orchestrates the conversation and decides when to use the knowledge base.

## 🚀 Getting Started

### 1. Prerequisites

- Python 3.10+
- A Google Cloud Project with BigQuery enabled.
- A Google Gemini API Key.

### 2. Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configuration

Create a `.env` file in the root directory with your credentials:

```ini
GEMINI_API_KEY=your_gemini_api_key
PROJECT_ID=your_google_cloud_project_id
DATASET_ID=your_bigquery_dataset_id
TABLE_ID=your_bigquery_table_id
PDF_FILENAME=your_document.pdf
```

### 4. Build the Knowledge Base (Ingestion)

Run the ingestion script to process your PDF and upload it to BigQuery. **You only need to do this once** (or whenever your PDF changes).

```bash
python create_database.py
```

*Look for the "✅ Ingestion Complete!" message.*

### 5. Run the Chatbot

Start the agent web server:

```bash
adk web .
```

Open your browser (usually at `http://localhost:8080`) to chat with your bot!

## 🧪 Testing

You can test your connections to BigQuery and Gemini separately to ensure everything is set up correctly:

```bash
python test.py
```

## 🛠️ Tech Stack

- **LLM**: Gemini 2.5 Flash Lite
- **Embeddings**: Google GenAI `text-embedding-004`
- **Vector Store**: Google BigQuery
- **Framework**: LangChain & Google ADK
