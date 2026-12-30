from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

sentences = [
    "How do I reset my password?",
    "Steps to recover my account login",
    "What is the refund policy in the EU?",
    "I love pizza",
]

vecs = model.encode(sentences, normalize_embeddings=True)
print("Each sentence became a vector of size:", vecs.shape[1])

similarity = vecs @ vecs.T
print(np.round(similarity, 2))