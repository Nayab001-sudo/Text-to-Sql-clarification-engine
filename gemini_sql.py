
from google import genai
from dotenv import load_dotenv
import os

from prompt_template import create_sql_prompt
from schema_context import get_database_schema
from sql_validator import validate_sql
from clarification_engine import check_clarification


# Load API key
load_dotenv(".env")

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def generate_sql(user_question):

    # Step 1: Get database schema
    database_schema = get_database_schema()

    # Step 2: Check if clarification is required
    clarification = check_clarification(
        user_question,
        database_schema
    )

    if clarification["needs_clarification"]:
        return {
            "success": False,
            "needs_clarification": True,
            "message": clarification["clarification_question"],
            "sql": None
        }

    # Step 3: Create SQL prompt
    prompt = create_sql_prompt(
        user_question,
        database_schema
    )

    # Step 4: Generate SQL using Gemini
    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=prompt
    )

    sql = response.text.strip()

    # Remove Markdown formatting
    sql = sql.replace("```sql", "").replace("```", "").strip()

    # Step 5: Validate generated SQL
    validation = validate_sql(sql)

    if not validation["valid"]:
        return {
            "success": False,
            "needs_clarification": False,
            "message": validation["message"],
            "sql": sql
        }

    return {
        "success": True,
        "needs_clarification": False,
        "message": validation["message"],
        "sql": sql
    }


# Main program
if __name__ == "__main__":

    question = input("Ask your database question: ")

    result = generate_sql(question)

    if result["needs_clarification"]:

        print("\nClarification Required:")
        print(result["message"])

    elif result["success"]:

        print("\nGenerated SQL:")
        print(result["sql"])

        print("\nValidation:")
        print(result["message"])

    else:

        print("\nSQL Rejected!")
        print("Reason:", result["message"])
