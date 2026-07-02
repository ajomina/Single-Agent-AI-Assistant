import faiss
import pickle
import numpy as np

from embedding import create_embedding


index = faiss.read_index(
    "vectorstore/index.faiss"
)

with open(
        "vectorstore/chunks.pkl",
        "rb"
) as f:

    chunks = pickle.load(f)


def search_documents(
        query,
        k=3
):

    q = create_embedding(query)

    q = np.array(
        [q]
    ).astype("float32")

    distances, indices = index.search(
        q,
        k
    )

    results = []

    for idx in indices[0]:

        results.append(
            chunks[idx]
        )

    return results