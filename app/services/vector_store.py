from qdrant_client import QdrantClient

client = QdrantClient(
    host="qdrant",
    port=6333
)
client.recreate_collection(
    collection_name="documents",
    vectors_config={
        "size": 384,
        "distance": "Cosine"
    }
)
client.upsert(
    collection_name="documents",
    points=points
)