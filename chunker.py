from document_loader import load_documents

def chunk_documents(chunk_size=200):

    docs = load_documents()

    chunks = []

    for doc in docs:

        text = doc["content"]

        for i in range(0, len(text), chunk_size):

            chunks.append({
                "source": doc["source"],
                "content": text[i:i + chunk_size]
            })

    return chunks