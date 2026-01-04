from typing import List, Dict
import uuid


def chunk_text(
    pages: List[Dict],
    chunk_size: int = 500,
    overlap: int = 50
) -> List[Dict]:
    """
    Chunk page-wise text into overlapping chunks with metadata.
    """
    chunks = []

    for page_data in pages:
        text = page_data["text"]
        page_num = page_data["page"]

        start = 0
        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end]

            chunks.append({
                "chunk_id": str(uuid.uuid4()),
                "page": page_num,
                "text": chunk_text,
                "source": "10th_std_science"
            })

            start = end - overlap

    return chunks


if __name__ == "__main__":
    from pdf_loader import load_pdf

    from config import PDF_PATH
    pages = load_pdf(PDF_PATH)
    pages = load_pdf(pdf_path)
    chunks = chunk_text(pages)

    print(f"Total chunks created: {len(chunks)}")
    print(chunks[0])
