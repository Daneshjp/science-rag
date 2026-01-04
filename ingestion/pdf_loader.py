from pypdf import PdfReader
from typing import List, Dict
import os
from pathlib import Path

def load_pdf(pdf_path: str) -> List[Dict]:
    """
    Load PDF and return page-wise text with metadata.
    """
    if not Path(pdf_path).exists():
        raise FileNotFoundError(f"PDF not found at {pdf_path}")

    reader = PdfReader(pdf_path)
    pages_data = []

    for page_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text()
        if text:
            pages_data.append({
                "page": page_num,
                "text": text.strip()
            })

    return pages_data


if __name__ == "__main__":
    # Simple test
    from config import PDF_PATH
    pages = load_pdf(PDF_PATH)
    pages = load_pdf(pdf_path)
    print(f"Loaded {len(pages)} pages")
    print(pages[0]["text"][:500])
