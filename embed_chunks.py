import json
from sentence_transformers import SentenceTransformer

with open("chunks.json", "r", encoding="utf-8") as f:
    chunks = json.load(f)

texts = []
for c in chunks:
    texts.append(c["text"])

model = SentenceTransformer("all-MiniLM-L6-v2")
vectors = model.encode(texts, normalize_embeddings=True)

print(len(vectors), "vectors")
print(vectors.shape)

from qdrant_client import QdrantClient, models

client = QdrantClient(path="qdrant_data")

if client.collection_exists("chunks"):
    client.delete_collection("chunks")

client.create_collection(
    collection_name="chunks",
    vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE),
)

points = []
for i, c in enumerate(chunks):
    point = models.PointStruct(id=i, vector=vectors[i].tolist(), payload=c)
    points.append(point)

client.upsert(collection_name="chunks", points=points)

print("Stored", client.count("chunks").count, "points")
client.close()