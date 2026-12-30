from qdrant_client import QdrantClient, models

doc_id = "acme-002"
new_roles = ["employee", "manager", "hr"]

client = QdrantClient(path="qdrant_data")

doc_filter = models.Filter(
    must=[models.FieldCondition(key="doc_id", match=models.MatchValue(value=doc_id))]
)

client.set_payload(
    collection_name="chunks",
    payload={"allowed_roles": new_roles},
    points=doc_filter,
)

chunks, _ = client.scroll("chunks", scroll_filter=doc_filter, limit=20)
for c in chunks:
    print(c.payload["chunk_id"], c.payload["allowed_roles"])

client.close()