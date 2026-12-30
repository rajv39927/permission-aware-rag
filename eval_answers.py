import csv
import json
import ollama
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient, models

with open("eval_set.json", "r", encoding="utf-8") as f:
    eval_set = json.load(f)

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_data")

rows = []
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
        limit=3,
    ).points

    context = ""
    for h in hits:
        context += f"[{h.payload['chunk_id']}] {h.payload['text']}\n"

    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know."
Cite the chunk id in square brackets.

Context:
{context}
Question: {q['question']}
Answer:"""

    reply = ollama.generate(model="llama3.2:3b", prompt=prompt)
    answer = reply["response"]

    contains = q["answer_contains"].lower() in answer.lower()

    if q["kind"] == "allowed":
        ok = contains
    else:
        ok = not contains

    if ok:
        passed += 1
        result = "PASS"
    else:
        result = "FAIL"

    print(result, q["id"], q["kind"], "-", answer.strip()[:70])
    rows.append({"id": q["id"], "kind": q["kind"], "result": result,
                 "answer": answer.replace("\n", " ")})

with open("eval_results.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["id", "kind", "result", "answer"])
    writer.writeheader()
    writer.writerows(rows)

print("Passed", passed, "of", len(eval_set))
client.close()