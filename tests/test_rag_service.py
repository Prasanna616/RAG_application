from app.services import rag_service


def test_ask_question_returns_answer_and_sources(monkeypatch):
    mock_chunks = [
        {
            "content": "A Kubernetes Pod is the smallest deployable unit.",
            "source": "kubernetes.pdf",
            "chunk_index": 2,
            "distance": 0.25,
        }
    ]

    def mock_retrieve(question, top_k=3):
        return {"retrieved_chunks": mock_chunks}

    def mock_generate_answer(question, context):
        return "A Pod is the smallest deployable unit in Kubernetes."

    monkeypatch.setattr(
        rag_service,
        "retrieve_relevant_chunks",
        mock_retrieve,
    )

    monkeypatch.setattr(
        rag_service,
        "generate_answer",
        mock_generate_answer,
    )

    result = rag_service.ask_question("What is a Pod?")

    assert result["question"] == "What is a Pod?"
    assert "smallest deployable unit" in result["answer"]
    assert result["sources"][0]["filename"] == "kubernetes.pdf"
    assert result["sources"][0]["chunk_index"] == 2


def test_ask_question_when_no_chunks_found(monkeypatch):
    def mock_retrieve(question, top_k=3):
        return {"retrieved_chunks": []}

    monkeypatch.setattr(
        rag_service,
        "retrieve_relevant_chunks",
        mock_retrieve,
    )

    result = rag_service.ask_question("What is a Pod?")

    assert result["answer"] == "No relevant information found."
    assert result["sources"] == []