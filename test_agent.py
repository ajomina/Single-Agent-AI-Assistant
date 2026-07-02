from agent import agent

questions = [

    "Calculate 120*15",

    "Show employees",

    "What is the leave policy?",

    "How many annual leave days are allowed?",

    "Show GitHub API information"

]

for q in questions:

    response = agent(q)

    print("\nQuestion:")
    print(q)

    print("\nPlan:")
    for step in response["plan"]:
        print(f"- {step}")

    print("\nReasoning:")
    for reason in response["reasoning"]:
        print(f"- {reason}")

    print("\nTool Used:")
    print(response["tool"])

    print("\nSummary:")
    print(response["summary"])

    print("\nAnswer:")
    print(response["answer"])

    print("\n" + "=" * 70)

    print("\nReport:")

    print(

        response["report"]

    )