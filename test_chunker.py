from chunker import chunk_documents

chunks = chunk_documents()

print("Total Chunks:", len(chunks))

for chunk in chunks:

    print("\nSource:", chunk["source"])

    print(chunk["content"])

    print("-" * 50)