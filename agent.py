from tools import calculator
from tools import query_database
from document_search import search_documents
from summarizer import summarize
from report_generator import generate_report
from tools import github_api

def agent(query):

    plan = []
    reasoning = []

    query_lower = query.lower()

    # -----------------------------------
    # Calculator Tool
    # -----------------------------------

    if any(op in query_lower for op in ["+", "-", "*", "/"]):

        plan.append(
            "Use Calculator Tool"
        )

        reasoning.append(
            "Mathematical expression detected"
        )

        expression = query_lower.replace(
            "calculate",
            ""
        ).strip()

        answer = calculator(
            expression
        )

        tool = "Calculator"

    # -----------------------------------
    # Database Tool
    # -----------------------------------

    elif any(word in query_lower for word in [

        "employee",
        "employees",
        "staff",
        "database",
        "hr"

    ]):

        plan.append(
            "Use Database Tool"
        )

        reasoning.append(
            "Employee information requested"
        )

        answer = query_database(

            "SELECT * FROM employees"

        )

        tool = "Database"
    elif any(word in query_lower for word in [

        "github",

        "api",

        "endpoint"

    ]):

        plan.append(

            "Use API Tool"

        )

        reasoning.append(

            "API information requested"

        )

        answer = github_api()

        tool = "API"
    # -----------------------------------
    # Document Search Tool
    # -----------------------------------

    else:

        plan.append(
            "Use Document Search Tool"
        )

        reasoning.append(
            "Policy or document-related query detected"
        )

        answer = search_documents(

            query

        )

        tool = "Document Search"

    # -----------------------------------
    # Summarization
    # -----------------------------------

    summary = summarize(

        answer

    )
    report_file = generate_report(

        query,

        tool,

        summary

    )
    return {

        "plan": plan,

        "reasoning": reasoning,

        "tool": tool,

        "summary": summary,

        "answer": answer,

        "report": report_file

    }