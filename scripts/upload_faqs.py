"""scripts/upload_faqs.py — embed faqs.csv and upsert into Pinecone (run once)."""
import csv
import os
import sys

# make `import app` work from anywhere
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pinecone import Pinecone

from app.config import settings

CSV_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "faqs.csv")


def main():
    # 1. read the CSV (20 question/answer rows)
    with open(CSV_PATH, encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    print(f"Loaded {len(rows)} FAQ rows.")

    # 2. embed each QUESTION -> 768-dim vector (must match the index)
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001",
        google_api_key=settings.google_api_key,
        output_dimensionality=768,
    )
    questions = [row["question"] for row in rows]
    values = embeddings.embed_documents(questions)

    # 3. build records: id + vector + metadata (keep the original text!)
    records = [
        {
            "id": f"faq-{i}",
            "values": vec,
            "metadata": {"question": row["question"], "answer": row["answer"]},
        }
        for i, (row, vec) in enumerate(zip(rows, values))
    ]

    # 4. upsert into the Pinecone index
    pc = Pinecone(api_key=settings.pinecone_api_key)
    index = pc.Index(settings.pinecone_index_name)
    index.upsert(vectors=records)

    # 5. verify
    print(f"Upserted {len(records)} vectors.")
    print(index.describe_index_stats())


if __name__ == "__main__":
    main()