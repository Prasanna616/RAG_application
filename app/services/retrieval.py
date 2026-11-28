from app.services.embedding import generate_embeddings
from app.services.vector_store import collection

DISTANCE_THRESHOLD = 0.80

def retrieve_relevant_chunks(
    question: str,
    top_k: int = 3
) -> dict:

    #generate embeddings for user question
    query_embedding = generate_embeddings([question])[0]

    #search ChromaDB
    results = collection.query(
        query_embeddings = [query_embedding],
        n_results=top_k,
        include=["documents","metadatas","distances"]
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    retrieved_chunks = []

    for document,metadata,distance in zip(
        documents,metadatas,distances
    ):
        if distance <= DISTANCE_THRESHOLD:
            retrieved_chunks.append({
                "content": document,
                "source": metadata["source"],
                "chunk_index": metadata["chunk_index"],
                "distance": distance
            })

    for document,metadata,distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        print("\nSource:",metadata["source"])
        print("Chunk:", metadata["chunk_index"])
        print("Distance:", distance)
        print("Content:", document[:300])

    return {
        "question": question,
        "retrieved_chunks": retrieved_chunks
    }
