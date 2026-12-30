from fastapi import FastAPI
from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer
import ollama
app = FastAPI()

model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_data")


@app.get("/ask")
def ask(question: str, tenant: str, role: str):
    q_vec = model.encode(question, normalize_embeddings=True).tolist()

    hits = client.query_points(
        "chunks",
        query=q_vec,
        query_filter=models.Filter(
            must=[
                models.FieldCondition(
                    key="tenant_id",
                    match=models.MatchValue(value=tenant),
                ),
                models.FieldCondition(
                    key="allowed_roles",
                    match=models.MatchValue(value=role),
                ),
            ]
        ),
        limit=3,
    ).points

    results = []
    for h in hits:
        results.append({
            "score": round(h.score, 2),
            "chunk_id": h.payload["chunk_id"],
            "text": h.payload["text"],
        })

        context = ""
    for r in results:
        context += f"[{r['chunk_id']}] {r['text']}\n"

    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know."
Cite the chunk id in square brackets.

Context:
{context}
Question: {question}
Answer:"""

    reply = ollama.generate(model="llama3.2:3b", prompt=prompt)

    return {"question": question, "answer": reply["response"], "sources": results}