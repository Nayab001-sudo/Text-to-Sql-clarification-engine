
from pydantic import BaseModel
from typing import Optional

class SQLResponse(BaseModel):
    sql_query: str
    explanation: str
    needs_clarification: bool
    clarification_question: Optional[str] = None


response = SQLResponse(
    sql_query="SELECT * FROM customers WHERE city = 'Mumbai';",
    explanation="This query finds all customers from Mumbai.",
    needs_clarification=False,
    clarification_question=None
)

print("STRUCTURED AI RESPONSE")
print("----------------------")

print("SQL Query:", response.sql_query)
print("Explanation:", response.explanation)
print("Needs Clarification:", response.needs_clarification)
print("Clarification Question:", response.clarification_question)


from pydantic import BaseModel, ValidationError
from typing import Optional

class SQLResponse(BaseModel):
    sql_query: str
    explanation: str
    needs_clarification: bool
    clarification_question: Optional[str] = None


try:
    response = SQLResponse(
        sql_query="SELECT * FROM customers;",
        explanation="This query gets all customers.",
        needs_clarification=False,
        clarification_question=None
    )

    print("VALIDATION SUCCESSFUL!")
    print(response)

except ValidationError as error:
    print("VALIDATION FAILED!")
    print(error)


print("\nTesting invalid response...")

try:
    invalid_response = SQLResponse(
        sql_query="SELECT * FROM customers;",
        explanation="This query gets all customers.",
        needs_clarification="maybe",
        clarification_question=None
    )

except ValidationError as error:
    print("Invalid data detected!")
    print(error)
