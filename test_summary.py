from document_search import search_documents
from summarizer import summarize

docs = search_documents(

    "leave policy"

)

summary = summarize(

    docs

)

print(summary)