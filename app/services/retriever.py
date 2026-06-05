from app.services.embedding_service import embed
from app.services.vector_store import client


def retrieve_context(query: str):

    query_vector = embed([query])[0]

    results = client.search(
        collection_name="documents",
        query_vector=query_vector,
        limit=5
    )

    return "\n".join(
        hit.payload["text"]
        for hit in results
    )