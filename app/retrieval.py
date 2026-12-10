import numpy as np
from app.embeddings import create_embeddings


def retrieve_relevant_chunks(question, chunks, top_k=3):
    if not chunks:
        return []

    question_embedding = create_embeddings([question])

    chunk_texts = [chunk["text"] for chunk in chunks]
    chunk_embeddings = create_embeddings(chunk_texts)

    similarities = np.dot(
        chunk_embeddings,
        question_embedding.T
    ).flatten()

    top_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in top_indices:
        result = chunks[index].copy()
        result["similarity"] = float(similarities[index])
        results.append(result)

    return results