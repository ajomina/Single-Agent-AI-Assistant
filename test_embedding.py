from embedding import create_embedding

vector = create_embedding(
    "Employees are entitled to annual leave."
)

print(type(vector))

print("Dimensions:", len(vector))