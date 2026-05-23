"""scripts/create_index.py — create the Pinecone index once (run once)."""
import os
import sys

# make `import app` work no matter where you launch from
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pinecone import Pinecone, ServerlessSpec

from app.config import settings

pc = Pinecone(api_key=settings.pinecone_api_key)
name = settings.pinecone_index_name

if pc.has_index(name):
    print(f"Index '{name}' already exists — nothing to do.")
else:
    pc.create_index(
        name=name,
        dimension=768,          # Gemini text-embedding-004 -> 768 numbers
        metric="cosine",        # similarity measure for semantic search
        spec=ServerlessSpec(cloud="aws", region="us-east-1"),  # free Starter tier
    )
    print(f"Created index '{name}' (768 dims, cosine).")

print(pc.describe_index(name))