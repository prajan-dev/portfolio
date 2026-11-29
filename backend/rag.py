import os
import json
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
from backend.vector_store import portfolio_collection



load_dotenv(Path(__file__).resolve().parent.parent / ".env")
client = OpenAI()
portfolio_path = Path(__file__).resolve().parent / "data" / "portfolio.md"

portfolio_text = portfolio_path.read_text(encoding="utf-8")
words = portfolio_text.split()
chunk_size =40
chunk_overlap= 10
step = chunk_size - chunk_overlap
chunks = []

for start in range(0, len(words), step):
    chunk_words = words[start:start + chunk_size]
    text_variable=" ".join(chunk_words)
    chunks.append({"text": text_variable,"source":portfolio_path.name})

    if start + chunk_size >= len(words):
        break
chunk_ids = [
    f"{portfolio_path.name}-{index}"
    for index in range(len(chunks))
]
chunk_texts = [chunk["text"] for chunk in chunks]
print(chunks)
first_chunk_text = chunks[0]["text"]

# Request first embedding
embedding_response = client.embeddings.create(
    model="text-embedding-3-small",
    input=chunk_texts,
)
for result in embedding_response.data:
    chunks[result.index]["embedding"] = result.embedding
print("Embeddings returned:", len(embedding_response.data))
# Extract and inspect the embedding
first_embedding = embedding_response.data[0].embedding
print("Embedding dimensions:", len(first_embedding))

chunk_embeddings = [chunk["embedding"] for chunk in chunks]


chunk_metadata = [
    {"source": chunk["source"]}
    for chunk in chunks
]

portfolio_collection.upsert(
    ids=chunk_ids,
    documents=chunk_texts,
    embeddings=chunk_embeddings,
    metadatas=chunk_metadata
)

print("Stored chunks:", portfolio_collection.count())

index_data = {
    "ids": chunk_ids,
    "documents": chunk_texts,
    "embeddings": chunk_embeddings,
    "metadatas": chunk_metadata
}

index_path = portfolio_path.parent / "portfolio_index.json"
index_path.write_text(
    json.dumps(index_data),
    encoding="utf-8"
)