
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer

# Get project root
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Load the embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

print("Embedding model loaded successfully!")

# Load chunks from JSON
input_path = PROJECT_ROOT / "data" / "chunks.json"

with open(input_path, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Total chunks loaded:", len(chunks))

# Extract text from each chunk
texts = [chunk["text"] for chunk in chunks]

# Generate embeddings in batches
embeddings = model.encode(
    texts,
    batch_size=32,
    show_progress_bar=True
)

# Attach embeddings to their corresponding chunks
for chunk, embedding in zip(chunks, embeddings):
    chunk["embedding"] = embedding.tolist()

# Save embedded chunks
output_path = PROJECT_ROOT / "data" / "embedded_chunks.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(chunks, file, ensure_ascii=False, indent=4)

print("\nEmbedding generation completed!")
print("Total embedded chunks:", len(chunks))
print("Embedding dimensions:", len(embeddings[0]))
print("Saved to:", output_path)

# Validate generated embeddings
print("\n--- Validation ---")

print("Total chunks:", len(chunks))
print("First chunk ID:", chunks[0]["chunk_id"])
print("First chunk page:", chunks[0]["page_number"])
print("Embedding dimensions:", len(chunks[0]["embedding"]))
print("Embedding data type:", type(chunks[0]["embedding"][0]))

# Check for missing or invalid embeddings
invalid_chunks = [
    chunk for chunk in chunks
    if len(chunk["embedding"]) != 384
]

print("Invalid embeddings:", len(invalid_chunks))