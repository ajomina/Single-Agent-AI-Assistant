import sqlite3

# ---------------------------
# Calculator Tool
# ---------------------------
def calculator(expression):
    try:
        result = eval(expression)
        return result
    except Exception as e:
        return f"Error: {e}"


# ---------------------------
# Database Query Tool
# ---------------------------
def query_database(sql_query):
    try:
        conn = sqlite3.connect("database/company.db")
        cursor = conn.cursor()

        cursor.execute(sql_query)
        rows = cursor.fetchall()

        conn.close()

        return rows

    except Exception as e:
        return str(e)
    
from duckduckgo_search import DDGS


def web_search(query):

    try:

        with DDGS() as ddgs:

            results = list(
                ddgs.text(
                    query,
                    max_results=5
                )
            )

        return results

    except Exception as e:

        return str(e)
    
import requests


def weather_api():

    response = requests.get(

        "https://api.github.com"

    )

    return response.json()

import requests

def github_api():

    response = requests.get(

        "https://api.github.com"

    )

    return response.json()


