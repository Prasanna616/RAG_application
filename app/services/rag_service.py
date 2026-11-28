from app.services.retrieval import retrieve_relevant_chunks
from app.services.llm_service import generate_answer

def ask_question(question: str) -> dict:

    #Step1: Retrieve elevant document chunks
    retrieval_result = retrieve_relevant_chunks(
        question,
        top_k=3
    )

    chunks = retrieval_result["retrieved_chunks"]

    if not chunks:
        return {
            "question": question,
            "answer": "No relevant information found.",
            "sources": []
        }

    #Step2 : Prepare context
    context = "\n\n".join(
        chunk["content"] for chunk in chunks
    )


    #Step3: Generate LLM response
    answer = generate_answer(
        question,
        context
    )

    #Step4: Collect source information
    sources = [
        {
            "filename": chunk["source"],
            "chunk_index": chunk["chunk_index"]
        }
        for chunk in chunks
    ]

    return {
        "question": question,
        "answer": answer,
        "sources": sources
    }