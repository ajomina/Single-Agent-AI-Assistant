from tools import web_search


results = web_search(

    "Latest AI trends 2026"

)

for r in results:

    print()

    print(r["title"])

    print(r["body"])

    print("-"*50)