from document_search import search_documents


results = search_documents(

    "How many annual leave days do employees get?"

)

for item in results:

    print()

    print(item["source"])

    print(item["content"])

    print("-" * 50)