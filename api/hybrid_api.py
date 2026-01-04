# science-rag/api/hybrid_api.py
from fastapi import APIRouter

router = APIRouter()

@router.post("/search")
def hybrid_search(payload: dict):
    question = payload.get("question")
    return {
        "source": "hybrid",
        "question": question,
        "answer": "Hybrid Vector + KG result (placeholder)"
    }
