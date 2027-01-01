from chromadb import ClientAPI
import chromadb
from src.config import (

    CHROMA_PERSIST_DIR, COLLECTION_NAME,

)


def connect_db() -> ClientAPI:
    return chromadb.PersistentClient(path=CHROMA_PERSIST_DIR)


class VectorRepository:
    def __init__(self, client:ClientAPI):
        self.collection = client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"},
        )


    def save(self, chunk_id: str, embedding: list[float], chunk: str, source: str) -> None:
        self.collection.upsert(
            ids=[chunk_id],
            embeddings=[embedding],
            documents=[chunk],
            metadatas=[{"source": source}],
        )

    def get_ids(self) -> set[str]:
        return set(self.collection.get(include=[])["ids"])

    def delete(self, chunk_ids: set[str]):
        if chunk_ids:
            self.collection.delete(ids=list(chunk_ids))

