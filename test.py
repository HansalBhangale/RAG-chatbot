import os
from dotenv import load_dotenv
from google.cloud import bigquery
import google.generativeai as genai

# 1. Load environment variables
load_dotenv()

def test_connections():
    print("--- Testing Connections ---")
    
    # TEST 1: Connect to BigQuery
    try:
        bq_client = bigquery.Client()
        print(f"✅ BigQuery Connected! Project: {bq_client.project}")
    except Exception as e:
        print(f"❌ BigQuery Failed: {e}")

    # TEST 2: Connect to Gemini
    try:
        api_key = os.getenv("GEMINI_API_KEY")
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel('gemini-2.5-flash-lite')
        response = model.generate_content("Hello! Are you working?")
        print(f"✅ Gemini Connected! Response: {response.text.strip()}")
    except Exception as e:
        print(f"❌ Gemini Failed: {e}")

if __name__ == "__main__":
    test_connections()