from agent import agent


print()

print("Single-Agent AI Assistant")

print()

while True:

    query = input(

        "\nAsk a question: "

    )

    if query.lower() == "exit":

        break

    response = agent(

        query

    )

    print()

    print("Plan")

    print(

        response["plan"]

    )

    print()

    print("Reasoning")

    print(

        response["reasoning"]

    )

    print()

    print("Tool")

    print(

        response["tool"]

    )

    print()

    print("Summary")

    print(

        response["summary"]

    )

    print()

    print("Report")

    print(

        response["report"]

    )