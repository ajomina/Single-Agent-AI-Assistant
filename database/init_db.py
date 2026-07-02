import sqlite3

conn = sqlite3.connect("database/company.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    designation TEXT NOT NULL,
    salary REAL
)
""")

sample_data = [
    ("John Smith", "HR", "Manager", 60000),
    ("Alice Johnson", "IT", "Developer", 70000),
    ("Michael Brown", "Finance", "Analyst", 65000),
    ("Sarah Wilson", "HR", "Recruiter", 50000)
]

cursor.executemany("""
INSERT INTO employees
(name, department, designation, salary)
VALUES (?, ?, ?, ?)
""", sample_data)

conn.commit()
conn.close()

print("Database created successfully.")