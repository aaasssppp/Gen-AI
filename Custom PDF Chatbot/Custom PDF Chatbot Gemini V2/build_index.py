"""
Optional one-off script to pre-build a FAISS index from all PDFs in uploads/.
Run this manually if you want to seed the index before starting the Flask app.
"""
from rag import embeddings, build_index

# Reuse the same build_index() logic defined in rag.py
# so the uploads/ folder and index path stay consistent.
build_index()

print("Index saved to faiss_index/")