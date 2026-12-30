import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient, models

with open("users.json", "r", encoding="utf-8") as f:
    users = json.load(f)

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_data")


def acl_filter(user):
    return models.Filter(
        must=[
            models.FieldCondition(
                key="tenant_id",
                match=models.MatchValue(value=user["tenant_id"]),
            ),
            models.FieldCondition(
                key="allowed_roles",
                match=models.MatchAny(any=user["roles"]),
            ),
        ]
    )


def retrieve(user, question, limit=5):
    q_vec = model.encode(question, normalize_embeddings=True).tolist()
    hits = client.query_points(
        "chunks", query=q_vec, query_filter=acl_filter(user), limit=limit
    ).points
    payloads = []
    for h in hits:
        payloads.append(h.payload)
    return payloads