import json


from pathlib import Path
import pymupdf

from text_cleaning import clean_text


PROJECT_ROOT = Path(__file__).resolve().parents[1]

pdf_path = PROJECT_ROOT / "data" / "sample_pdfs" / "rag_original_paper.pdf"

pages = []

with pymupdf.open(pdf_path) as document:

    print("Total pages:", len(document))

    for page_number, page in enumerate(document, start=1):

        raw_text = page.get_text()

        cleaned_text = clean_text(raw_text)

        page_data = {
            "page_number": page_number,
            "text": cleaned_text
        }

        pages.append(page_data)

        print(f"Page {page_number}: {len(cleaned_text)} characters")

print("\nFirst page preview:")
print(pages[0]["text"][:1000])

# Save extracted pages as JSON

output_path = PROJECT_ROOT / "data" / "extracted_pages.json"

with open(output_path, "w", encoding="utf-8") as file:
    json.dump(pages, file, ensure_ascii=False, indent=4)

print("\nExtracted data saved successfully!")