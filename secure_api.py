import os
import json
import time
import jwt
import ollama
import sqlite3
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from qdrant_client import QdrantClient, models
from sentence_transformers import SentenceTransformer

SECRET = os.environ.get("JWT_SECRET", "dev-only-secret-please-change-this-key")

with open("users.json", "r", encoding="utf-8") as f:
    users = json.load(f)

app = FastAPI()
security = HTTPBearer()
model = SentenceTransformer("all-MiniLM-L6-v2")
client = QdrantClient(path="qdrant_data")

audit_db = sqlite3.connect("audit.db")
audit_db.execute("""
CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT,
    user_id TEXT,
    tenant_id TEXT,
    query TEXT,
    chunk_ids TEXT
)
""")
audit_db.commit()
audit_db.close()


def log_request(user, question, chunk_ids):
    db = sqlite3.connect("audit.db")
    db.execute(
        "INSERT INTO audit_log (ts, user_id, tenant_id, query, chunk_ids) VALUES (?, ?, ?, ?, ?)",
        (time.strftime("%Y-%m-%d %H:%M:%S"), user["user_id"], user["tenant_id"],
         question, ",".join(chunk_ids)),
    )
    db.commit()
    db.close()


@app.get("/login")
def login(user_id: str):
    for u in users:
        if u["user_id"] == user_id:
            payload = {
                "user_id": u["user_id"],
                "tenant_id": u["tenant_id"],
                "roles": u["roles"],
                "exp": int(time.time()) + 3600,
            }
            return {"token": jwt.encode(payload, SECRET, algorithm="HS256")}
    raise HTTPException(status_code=401, detail="Unknown user")


def get_user(creds: HTTPAuthorizationCredentials = Depends(security)):
    try:
        return jwt.decode(creds.credentials, SECRET, algorithms=["HS256"])
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

def chunk_allowed(user, payload):
    if payload["tenant_id"] != user["tenant_id"]:
        return False
    for role in user["roles"]:
        if role in payload["allowed_roles"]:
            return True
    return False

@app.get("/ask")
def ask(question: str, user: dict = Depends(get_user)):
    q_vec = model.encode(question, normalize_embeddings=True).tolist()

    hits = client.query_points(
        "chunks",
        query=q_vec,
        query_filter=models.Filter(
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
        ),
        limit=3,
    ).points

    sources = []
    context = ""
    for h in hits:
        if not chunk_allowed(user, h.payload):
            print("ALERT: blocked chunk", h.payload["chunk_id"], "for", user["user_id"])
            continue
        sources.append({"score": round(h.score, 2),
                        "chunk_id": h.payload["chunk_id"],
                        "text": h.payload["text"]})
        context += f"[{h.payload['chunk_id']}] {h.payload['text']}\n"
    chunk_ids = []
    for s in sources:
        chunk_ids.append(s["chunk_id"])
    log_request(user, question, chunk_ids)
    prompt = f"""Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know."
Cite the chunk id in square brackets.

Context:
{context}
Question: {question}
Answer:"""

    reply = ollama.generate(model="llama3.2:3b", prompt=prompt)
    return {"user": user["user_id"], "answer": reply["response"], "sources": sources}
@app.get("/admin/who-read")
def who_read(doc_id: str, user: dict = Depends(get_user)):
    if "hr" not in user["roles"]:
        raise HTTPException(status_code=403, detail="HR only")

    db = sqlite3.connect("audit.db")
    rows = db.execute(
        "SELECT ts, user_id, query FROM audit_log WHERE tenant_id = ? AND chunk_ids LIKE ?",
        (user["tenant_id"], "%" + doc_id + "%"),
    ).fetchall()
    db.close()

    readers = []
    for r in rows:
        readers.append({"ts": r[0], "user_id": r[1], "query": r[2]})

    return {"doc_id": doc_id, "readers": readers}