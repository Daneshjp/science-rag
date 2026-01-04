import networkx as nx
from typing import List, Dict


def build_knowledge_graph(entities: List[Dict]) -> nx.DiGraph:
    """
    Build a directed Knowledge Graph using NetworkX.
    """
    G = nx.DiGraph()

    for entity in entities:
        node_id = f"{entity['type']}::{entity['value']}"
        G.add_node(node_id, **entity)

    # Simple linking logic (can be expanded later)
    chapters = [e for e in entities if e["type"] == "Chapter"]
    formulas = [e for e in entities if e["type"] == "Formula"]

    for chapter in chapters:
        chap_node = f"Chapter::{chapter['value']}"
        for formula in formulas:
            if abs(chapter["page"] - formula["page"]) <= 2:
                form_node = f"Formula::{formula['value']}"
                G.add_edge(chap_node, form_node, relation="USES_FORMULA")

    return G

if __name__ == "__main__":
    from ingestion.pdf_loader import load_pdf
    from ingestion.chunker import chunk_text
    from kg.entity_extractor import extract_entities


    from config import PDF_PATH
    pages = load_pdf(PDF_PATH)
    chunks = chunk_text(pages)
    entities = extract_entities(chunks)

    graph = build_knowledge_graph(entities)

    print("Total nodes:", graph.number_of_nodes())
    print("Total edges:", graph.number_of_edges())
