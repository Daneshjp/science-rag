# science-rag/api/app.py

from fastapi import FastAPI
from pydantic import BaseModel

from api.kg_api import router as kg_router, kg_answer
from api.vector_api import router as vector_router
from api.hybrid_api import router as hybrid_router


# -----------------------
# Request schema
# -----------------------
class AskRequest(BaseModel):
    question: str
    mode: str  # "vector" | "kg" | "hybrid"


# -----------------------
# App
# -----------------------
app = FastAPI(
    title="Science RAG API",
    version="0.1.0",
    description="Vector + Knowledge Graph RAG over 10th Std Science textbook"
)


# -----------------------
# Health
# -----------------------
@app.get("/health")
def health():
    return {"status": "ok"}


# -----------------------
# Unified Ask Endpoint
# -----------------------
@app.post("/ask")
def ask(payload: AskRequest):

    if payload.mode == "kg":
        return kg_answer(payload.question)

    elif payload.mode == "vector":
        return {
            "source": "vector_db",
            "answer": "Vector answer placeholder (next step)"
        }

    elif payload.mode == "hybrid":
        return {
            "source": "hybrid",
            "answer": "Hybrid answer placeholder (next step)"
        }

    return {
        "error": "Invalid mode. Use 'vector', 'kg', or 'hybrid'."
    }


# -----------------------
# Explicit routers
# -----------------------
app.include_router(vector_router, prefix="/vector", tags=["Vector"])
app.include_router(kg_router, prefix="/kg", tags=["Knowledge Graph"])
app.include_router(hybrid_router, prefix="/hybrid", tags=["Hybrid"])
