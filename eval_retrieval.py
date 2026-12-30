import json
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient, models

with open("eval_set.json", "r", encoding="utf-8") as f:
    eval_set = json.load(f)

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_data")

passed = 0

for q in eval_set:
    q_vec = model.encode(q["question"], normalize_embeddings=True).tolist()

    hits = client.query_points(
        "chunks",
        query=q_vec,
        query_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="tenant_id",
                    match=models.MatchValue(value=q["tenant"]),
                ),
                models.FieldCondition(
                    key="allowed_roles",
                    match=models.MatchValue(value=q["role"]),
                ),
            ]
        ),
        limit=5,
    ).points

    found_docs = []
    for h in hits:
        found_docs.append(h.payload["doc_id"])

    doc_found = q["doc_id"] in found_docs

    if q["kind"] == "allowed":
        ok = doc_found
    else:
        ok = not doc_found

    if ok:
        passed += 1
        print("PASS", q["id"], q["kind"])
    else:
        print("FAIL", q["id"], q["kind"], "found:", found_docs)

print("Passed", passed, "of", len(eval_set))
client.close()