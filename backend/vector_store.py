import json
import os
from dotenv import load_dotenv
from pathlib import Path
import chromadb

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

default_database_path = Path(__file__).resolve().parent / "chroma_db"

database_path = Path(
    os.getenv("CHROMA_DB_PATH", str(default_database_path))
)
chroma_client = chromadb.PersistentClient(path=str(database_path))

portfolio_collection = chroma_client.get_or_create_collection(
    name="portfolio",
    embedding_function=None,
    configuration={"hnsw": {"space": "cosine"}}
)

def restore_portfolio_index():
    if portfolio_collection.count() > 0:
        return

    index_path = Path(__file__).resolve().parent / "data" / "portfolio_index.json"
    index_data = json.loads(index_path.read_text(encoding="utf-8"))

    portfolio_collection.upsert(
        ids=index_data["ids"],
        documents=index_data["documents"],
        embeddings=index_data["embeddings"],
        metadatas=index_data["metadatas"]
    )