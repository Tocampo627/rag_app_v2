import os
import hashlib
from src.repositories.vector_repo import connect_db, VectorRepository
from src.config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)
from src.embedding_service import EmbeddingService

def build_hashed_chunk_id(source:str, chunk:str) -> str:
    # deterministic hashing algorith will allow us to save the ids as unique, but ensure same hashed items match in future checks
    return hashlib.sha256(f"{source}|{chunk}".encode("utf-8")).hexdigest()

def build_wanted_chunks(documents: list[dict]) -> dict[str, tuple[str, str]]:
    wanted_chunks = {}

    for doc in documents:
        source:str = doc["source"]
        for chunk in chunk_text(doc["content"]):
           chunk_id = build_hashed_chunk_id(source,chunk)
           wanted_chunks[chunk_id] =  (chunk,source)

    return wanted_chunks


def load_documents(data_path: str) -> list[dict]:
    documents = []
    print("Working directory:", os.getcwd())
    print("Searching for:", os.path.abspath(data_path))
    for filename in os.listdir(data_path):
        if filename.endswith(".md"):
            filepath = os.path.join(data_path, filename)
            with open(filepath, "r",encoding="utf-8") as f:
                content:str = f.read()
            documents.append({"content": content, "source": filename})
    return documents


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        if chunk.strip():
            chunks.append(chunk.strip())
        start = end - overlap
    return chunks



def ingest_documents(data_dir: str = "data") -> tuple[int,int]:
    wanted = build_wanted_chunks(load_documents(data_dir))
    if not wanted:
        # prevents deletion of the whole DB
        raise ValueError(f"No document content found in {data_dir}")

    embedder = EmbeddingService()
    repo = VectorRepository(connect_db())
    existing_id = repo.get_ids()

    # get the new data, and stale data
    to_add = wanted.keys() - existing_id
    to_delete = existing_id - wanted.keys()

    for chunk_id in to_add:
        chunk,source = wanted[chunk_id]
        repo.save(chunk_id, embedder.embed(chunk),chunk,source)

    # get rid of stale data
    repo.delete(to_delete)

    return len(to_add), len(to_delete)


if __name__ == "__main__":
    added, deleted = ingest_documents()
    print(f"Added {added} chunks, deleted {deleted}")