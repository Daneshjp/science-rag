# science-rag/api/kg_api.py

from fastapi import APIRouter
from kg.graph_builder import build_knowledge_graph
from config import PDF_PATH
from ingestion.pdf_loader import load_pdf
from ingestion.chunker import chunk_text
from kg.entity_extractor import extract_entities

router = APIRouter()

# Build KG once (startup-style)
pages = load_pdf(PDF_PATH)
chunks = chunk_text(pages)
entities = extract_entities(chunks)
GRAPH = build_knowledge_graph(entities)


def kg_answer(question: str):
    """
    REAL KG answer logic (simple for now)
    """
    # Placeholder traversal logic
    formulas = [
        n for n, d in GRAPH.nodes(data=True)
        if d.get("type") == "Formula"
    ]

    return {
        "source": "knowledge_graph",
        "question": question,
        "answer": formulas[:10]  # sample
    }


@router.post("/query")
def kg_query(payload: dict):
    return kg_answer(payload["question"])
