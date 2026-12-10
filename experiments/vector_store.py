
import json
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer


# Get project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]


# Initialize ChromaDB
client = chromadb.PersistentClient(
    path=str(PROJECT_ROOT / "vector_store")
)

collection = client.get_or_create_collection(
    name="study_documents",
    metadata={"hnsw:space": "cosine"},
    embedding_function=None
)

print("ChromaDB initialized!")
print("Collection:", collection.name)


# Load embedded chunks
input_path = PROJECT_ROOT / "data" / "embedded_chunks.json"

with open(input_path, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Total chunks loaded:", len(chunks))


# Prepare data
ids = [chunk["chunk_id"] for chunk in chunks]
documents = [chunk["text"] for chunk in chunks]
embeddings = [chunk["embedding"] for chunk in chunks]

metadatas = [
    {
        "source": chunk["source"],
        "page_number": chunk["page_number"]
    }
    for chunk in chunks
]


# Store chunks in ChromaDB
collection.upsert(
    ids=ids,
    documents=documents,
    embeddings=embeddings,
    metadatas=metadatas
)

print("Total records in database:", collection.count())


# Load the same embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)


# User query
question = "How does the retrieval component work in RAG?"# Convert question into an embedding
query_embedding = model.encode(question).tolist()


# Search ChromaDB
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=5,
    include=["documents", "metadatas", "distances"]
)


# Display retrieved results
print("\n--- Retrieved Results ---")

for i in range(len(results["ids"][0])):

    chunk_id = results["ids"][0][i]
    document = results["documents"][0][i]
    metadata = results["metadatas"][0][i]
    distance = results["distances"][0][i]

    similarity = 1 - distance

    print(f"\nResult {i + 1}")
    print("Chunk ID:", chunk_id)
    print("Source:", metadata["source"])
    print("Page:", metadata["page_number"])
    print("Cosine distance:", round(distance, 4))
    print("Approx. cosine similarity:", round(similarity, 4))
    print("Text:", document[:400])
