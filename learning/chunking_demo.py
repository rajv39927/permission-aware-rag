def chunk_text(text, chunk_size=10, overlap=3):
    words = text.split()
    step = chunk_size - overlap
    chunks = []
    for start in range(0, len(words), step):
        chunk = " ".join(words[start:start + chunk_size])
        chunks.append(chunk)
    return chunks


sample = "Acme employees receive 20 days of paid annual leave per year. Leave requests must be submitted two weeks in advance through the HR portal. Unused leave can be carried over for up to 5 days."

result = chunk_text(sample)
print(len(result), "chunks")
print(result[0])
print(result[-1])