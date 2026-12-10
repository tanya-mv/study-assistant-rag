
import json
from pathlib import Path


def chunk_text(text, chunk_size=500, overlap=100):
    """Split text into overlapping fixed-size chunks."""

    # Validate input parameters
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be non-negative and smaller than chunk_size")

    chunks = []

    step = chunk_size - overlap
    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end]
        chunks.append(chunk)

        # Stop if this chunk has already reached the end of the text
        if end >= len(text):
            break

        start += step

    return chunks


def process_document(pages, source):
    """Generate chunks while preserving document metadata."""

    all_chunks = []
    chunk_counter = 1

    for page in pages:
        page_number = page["page_number"]
        text = page["text"]

        page_chunks = chunk_text(text)

        for chunk in page_chunks:
            chunk_data = {
                "chunk_id": f"chunk_{chunk_counter}",
                "source": source,
                "page_number": page_number,
                "text": chunk
            }

            all_chunks.append(chunk_data)
            chunk_counter += 1

    return all_chunks


# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Load extracted PDF pages
input_path = PROJECT_ROOT / "data" / "extracted_pages.json"

with open(input_path, "r", encoding="utf-8") as file:
    pages = json.load(file)


# Generate chunks
chunks = process_document(
    pages,
    source="rag_original_paper.pdf"
)


# Calculate chunk size statistics
chunk_lengths = [len(chunk["text"]) for chunk in chunks]

print("\nChunk size statistics:")
print("Maximum:", max(chunk_lengths))
print("Minimum:", min(chunk_lengths))
print("Average:", sum(chunk_lengths) / len(chunk_lengths))

print("Total pages:", len(pages))
print("Total chunks:", len(chunks))


# Display first and last chunks for inspection
print("\nFirst chunk:")
print(chunks[0])

print("\nLast chunk:")
print(chunks[-1])

# Save generated chunks as JSON
output_path = PROJECT_ROOT / "data" / "chunks.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(chunks, file, ensure_ascii=False, indent=4)

print("\nChunks saved successfully!")