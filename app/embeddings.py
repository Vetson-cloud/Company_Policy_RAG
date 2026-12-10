
import numpy as np
from fastembed import TextEmbedding

MODEL_NAME = "BAAI/bge-small-en-v1.5"

model = TextEmbedding(model_name=MODEL_NAME)


def create_embeddings(texts):
    embeddings = list(model.embed(texts))

    return np.array(embeddings, dtype="float32")
