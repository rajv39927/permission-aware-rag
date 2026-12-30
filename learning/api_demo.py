from fastapi import FastAPI

app = FastAPI()


@app.get("/hello")
def hello():
    return {"message": "Hello from my RAG API"}
@app.get("/ask")
def ask(question: str, tenant: str, role: str):
    return {"question": question, "tenant": tenant, "role": role}