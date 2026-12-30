import json


def chunk_text(text, chunk_size=10, overlap=3):
    words = text.split()
    step = chunk_size - overlap
    chunks = []
    for start in range(0, len(words), step):
        chunk = " ".join(words[start:start + chunk_size])
        chunks.append(chunk)
    return chunks


with open("corpus.json", "r", encoding="utf-8") as f:
    documents = json.load(f)

all_chunks = []

for doc in documents:
    pieces = chunk_text(doc["text"])
    for i, piece in enumerate(pieces):
        chunk = {
            "chunk_id": f"{doc['doc_id']}-{i}",
            "doc_id": doc["doc_id"],
            "tenant_id": doc["tenant_id"],
            "allowed_roles": doc["allowed_roles"],
            "text": piece,
        }
        all_chunks.append(chunk)

with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(all_chunks, f, indent=2)

print("Saved", len(all_chunks), "chunks")
print(all_chunks[0])