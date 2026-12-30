import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient, models

with open("users.json", "r", encoding="utf-8") as f:
    users = json.load(f)


def find_user(user_id):
    for u in users:
        if u["user_id"] == user_id:
            return u
    return None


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


model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_data")

user = find_user("u-meera")
question = "What is the CEO salary?"

q_vec = model.encode(question, normalize_embeddings=True).tolist()
hits = client.query_points(
    "chunks", query=q_vec, query_filter=acl_filter(user), limit=3
).points

print("User:", user["name"], user["roles"])
for h in hits:
    print(round(h.score, 2), h.payload["chunk_id"], "-", h.payload["text"])

client.close()