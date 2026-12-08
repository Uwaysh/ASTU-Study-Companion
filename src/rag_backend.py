
from app import load_or_build_index
from src.retrieval import create_query_engine


def get_query_engine():
    """Load the existing RAG index and create a query engine."""
    index = load_or_build_index()
    query_engine = create_query_engine(index)
    return query_engine


def ask_question(query_engine, question):
    """Ask a question and return the answer and its sources."""

    response = query_engine.query(question)

    answer = str(response)

    sources = []

    for node in response.source_nodes:
        metadata = node.metadata

        filename = metadata.get(
            "file_name", "Unknown document"
        )

        page = metadata.get(
            "page_label", "Unknown page"
        )

        sources.append({
            "filename": filename,
            "page": page
        })

    return answer, sources
