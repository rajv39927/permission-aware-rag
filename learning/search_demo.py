from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient, models

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_data")

user_tenant = "acme"
user_role = "employee"
question = "What is the CEO salary?"
q_vec = model.encode(question, normalize_embeddings=True).tolist()

hits = client.query_points(
    "chunks",
    query=q_vec,
        query_filter=models.Filter(
        must=[
            models.FieldCondition(
                key="tenant_id",
                match=models.MatchValue(value=user_tenant),
            ),
            models.FieldCondition(
                key="allowed_roles",
                match=models.MatchValue(value=user_role),
            ),
        ]
    ),
    limit=3,
).points

for h in hits:
    print(round(h.score, 2), h.payload["chunk_id"], h.payload["tenant_id"], "-", h.payload["text"])
context = ""
for h in hits:
    context += f"[{h.payload['chunk_id']}] {h.payload['text']}\n"

prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know."
Cite the chunk id in square brackets.

Context:
{context}
Question: {question}
Answer:"""

import ollama

result = ollama.generate(model="llama3.2:3b", prompt=prompt)
answer = result["response"]

print("QUESTION:", question)
print("ANSWER:", answer)
client.close()