from tools import query_database

result = query_database(
    "SELECT * FROM employees"
)

print(result)