
# Text-to-SQL with Clarification Engine

An AI-powered application that converts natural language questions into SQL queries using Google Gemini and PostgreSQL.

## Project Overview

This project allows users to interact with a PostgreSQL database using simple English questions instead of writing SQL manually.

It also includes a Clarification Engine that asks follow-up questions when the user's request is ambiguous.

## Features

- Natural Language to SQL Generation
- Google Gemini AI Integration
- Database Schema Awareness
- Interactive Clarification Engine
- SQL Query Validation using SQLGlot
- Read-Only SQL Execution
- PostgreSQL Database Integration
- Automated Unit Testing

## Technology Stack

- Python
- PostgreSQL
- Google Gemini API
- SQLGlot
- Pydantic
- Psycopg2
- Python-dotenv
- Unittest

## Project Workflow

1. User enters a question in English.
2. Clarification Engine checks whether the question is clear.
3. Gemini generates the SQL query.
4. SQL Validator checks the generated query.
5. PostgreSQL executes the query in read-only mode.
6. Results are displayed to the user.

## Example

**User Question:**

Show all customers from Mumbai.

**Generated SQL:**

```sql
SELECT * FROM customers WHERE city = 'Mumbai';
```

**Result:**

Customer records from Mumbai are displayed.

## Database Tables

- Customers
- Products
- Orders

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project folder:

```bash
cd text-to-sql-clarification-engine
```

Install dependencies:

```bash
py -m pip install google-genai psycopg2-binary pydantic python-dotenv sqlglot
```

## Environment Configuration

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Create a `database_config.env` file:

```env
DB_HOST=localhost
DB_NAME=textsql_db
DB_USER=postgres
DB_PASSWORD=YOUR_POSTGRES_PASSWORD
DB_PORT=5432
```

Never upload API keys or database passwords to GitHub.

## Run the Project

```bash
py main.py
```

## Run Automated Tests

Run all tests:

```bash
py -m unittest discover -v
```

## Testing Results

- SQL Validator: 7 tests passed
- Clarification Engine: 5 tests passed
- SQL Executor: 3 tests passed
- Total: 15 tests passed

## Future Improvements

- Multi-turn conversation memory
- Advanced clarification handling
- Improved SQL security
- Web-based user interface
- Query explanation feature
- Better error handling

## Author

Developed as an AI Engineering portfolio project.
