from sentence_transformers import SentenceTransformer 

#Load the emdedding model once
model = SentenceTransformer("all-MiniLM-L6-v2")
#For this model, each text chunk produces a vector of 384 dimensions.

def generate_embeddings(text_chunks: list[str]) -> list[list[float]]:
    """
    Convert text chunks into numerical embeddings.
    """

    embeddings = model.encode(
        text_chunks,
        normalize_embeddings=True #normalize the generated vectors
    )

    #tolist() converts Numpy output into python lists
    return embeddings.tolist()