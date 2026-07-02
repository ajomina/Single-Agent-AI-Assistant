from tools import calculator
from tools import query_database
from tools import web_search

from document_search import search_documents


TOOLS = {

    "calculator": calculator,

    "database": query_database,

    "document": search_documents,

    "web": web_search

}