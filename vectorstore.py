import faiss
import pickle
import numpy as np

from chunker import chunk_documents
from embedding import create_embedding


def build_vectorstore():

    chunks = chunk_documents()

    texts = [c["content"] for c in chunks]

    vectors = np.array(
        [create_embedding(text) for text in texts]
    ).astype("float32")

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(vectors)

    faiss.write_index(
        index,
        "vectorstore/index.faiss"
    )

    with open(
        "vectorstore/chunks.pkl",
        "wb"
    ) as f:

        pickle.dump(
            chunks,
            f
        )

    print("Vectorstore created.")

    print("Vectors:", index.ntotal)


if __name__ == "__main__":
    build_vectorstore()