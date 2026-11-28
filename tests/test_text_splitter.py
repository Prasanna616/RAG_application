from app.services.text_splitter import split_text

def test_split_text_return_chunks():
    text = " ".join(["word"] * 1200 )

    chunks = split_text(text,chunk_size=500,overlap=100)

    assert len(chunks) == 3


def test_split_text_chunks_have_overlap():
    text = " ".join(["word"] * 600)

    chunks = split_text(text, chunk_size=500, overlap=100)

    first_chunk_words = chunks[0].split()
    second_chunks_words = chunks[1].split()

    assert first_chunk_words[-100:] == second_chunks_words[:100]

def test_split_text_empty_input():
    chunks = split_text("")

    assert chunks == []