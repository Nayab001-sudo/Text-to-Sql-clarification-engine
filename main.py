
from gemini_sql import generate_sql
from sql_executor import execute_sql


def run_text_to_sql():

    print("\n================================")
    print(" TEXT TO SQL AI ASSISTANT")
    print("================================")

    question = input("\nAsk your database question: ")

    if not question.strip():
        print("\nPlease enter a valid question.")
        return

    print("\nProcessing your question...")

    result = generate_sql(question)

    # Step 1: Handle clarification
    if result["needs_clarification"]:

        print("\nClarification Required:")
        print(result["message"])

        answer = input("\nYour answer: ").strip()

        allowed_tables = [
            "customers",
            "products",
            "orders"
        ]

        table = answer.lower()

        if table not in allowed_tables:
            print("\nInvalid table name. Please use customers, products, or orders.")
            return

        # Convert ambiguous question into a clear question
        clarified_question = f"Show all records from {table}"

        print("\nProcessing your clarified question...")

        result = generate_sql(clarified_question)

    # Step 2: Check SQL generation
    if not result["success"]:

        print("\nSQL Generation Failed:")
        print(result["message"])
        return

    # Step 3: Display generated SQL
    print("\nGenerated SQL:")
    print(result["sql"])

    # Step 4: Execute SQL
    print("\nExecuting query...")

    execution = execute_sql(result["sql"])

    if not execution["success"]:
        print("\nExecution Failed:")
        print(execution["message"])
        return

    # Step 5: Display results
    print("\nQuery executed successfully!")
    print("\nDatabase Results:")

    columns = execution["columns"]
    rows = execution["results"]

    print(" | ".join(str(column) for column in columns))
    print("-" * 70)

    for row in rows:
        print(" | ".join(str(value) for value in row))

    print("\nTotal rows:", len(rows))


if __name__ == "__main__":
    run_text_to_sql()
