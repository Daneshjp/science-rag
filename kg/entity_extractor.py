import re
from typing import List, Dict

# ================================
# REGEX DEFINITIONS
# ================================

CHAPTER_PATTERN = re.compile(
    r"""
    (
        chapter\s+\d+.* |
        unit\s+\d+.* |
        ^\d+\.\s+[A-Z][A-Za-z\s]{3,}$
    )
    """,
    re.IGNORECASE | re.MULTILINE | re.VERBOSE
)

FORMULA_PATTERN = re.compile(
    r"[A-Za-z][A-Za-z0-9_]*\s*=\s*[^=\n]{2,}"
)

# ================================
# ENTITY EXTRACTION
# ================================

def extract_entities(chunks: List[Dict]) -> List[Dict]:
    entities: List[Dict] = []

    seen_chapter_numbers = set()
    last_chapter_page = -10  # enforce page gap

    for chunk in chunks:
        text = chunk["text"]
        page = chunk["page"]

        # -------- CHAPTER EXTRACTION --------
        for match in CHAPTER_PATTERN.finditer(text):
            chapter_text = match.group().strip()

            num_match = re.search(r"\d+", chapter_text)
            if not num_match:
                continue

            chapter_num = num_match.group()

            # Unique chapter number only
            if chapter_num in seen_chapter_numbers:
                continue

            # Must be sufficiently far from previous chapter
            if page - last_chapter_page < 3:
                continue

            seen_chapter_numbers.add(chapter_num)
            last_chapter_page = page

            entities.append({
                "type": "Chapter",
                "value": chapter_text,
                "page": page
            })

        # -------- FORMULA EXTRACTION --------
        for match in FORMULA_PATTERN.finditer(text):
            formula_value = match.group().strip()
            if len(formula_value) < 6:
                continue

            entities.append({
                "type": "Formula",
                "value": formula_value,
                "page": page
            })

    return entities
