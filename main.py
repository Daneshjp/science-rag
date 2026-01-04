from ingestion.pdf_loader import load_pdf
from ingestion.chunker import chunk_text
from vector.embedder import Embedder
from vector.vector_store import VectorStore
from config import PDF_PATH


pages = load_pdf(PDF_PATH)



def build_vector_db():
    print("Loading PDF...")
    pages = load_pdf(PDF_PATH)

    print("Chunking text...")
    chunks = chunk_text(pages)

    texts = [c["text"] for c in chunks]

    print("Embedding chunks...")
    embedder = Embedder()
    embeddings = embedder.embed_texts(texts)

    print("Storing in Vector DB...")
    store = VectorStore(dim=embeddings.shape[1])
    store.add(embeddings, chunks)
    store.save()

    print("Vector DB build complete ✅")


if __name__ == "__main__":
    build_vector_db()
