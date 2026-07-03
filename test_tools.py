from tools import calculator
from tools import query_database
from tools import web_search
from tools import github_api


print("\nCalculator")
print(calculator("150*12+500"))

print("\nDatabase")
print(query_database(
    "SELECT name FROM employees"
))

print("\nWeb Search")

results = web_search(
    "Latest AI trends"
)

for item in results[:2]:

    print(item["title"])

    print(item["body"])

    print()


print("\nGitHub API")

data = github_api()

print(
    data["current_user_url"]
)