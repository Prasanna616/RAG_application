import os
import uuid

import chromadb
from dotenv import load_dotenv

load_dotenv()

CHROMA_DB_DIR = os.getenv(
    "CHROMA_DB_DIR",
    "data/chroma_db"
)

os.makedirs(CHROMA_DB_DIR, exist_ok=True)

# Create persistent ChromaDB client
client = chromadb.PersistentClient(
    path=CHROMA_DB_DIR
)

#Create or retrieve collection
collection = client.get_or_create_collection(
    name="knowledge_base",
    metadata={"hnsw:space": "cosine"}
)

def store_embeddings(
    chunks: list[str],
    embeddings: list[list[float]],
    filename: str
):
    """
    Store document chunks and eembeddings in ChromaDB.
    """

    ids = [str(uuid.uuid4()) for _ in chunks ]

    metadatas = [
        {
            "source": filename,
            "chunk_index": index
        }
        for index in range(len(chunks))
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return {
        "stored_chunks": len(chunks),
        "document": filename
    }

def list_stored_documents():
    results = collection.get(
        include=["metadatas"]
    )

    document = set()

    for metadata in results["metadatas"]:
        if metadata and "source" in metadata:
            document.add(metadata["source"])

    return sorted(document)

def delete_document(filename: str):
    collection.delete(
        where={"source": filename}
    )

    return {
        "message": "Document deleted successfully",
        "filename": filename
    }