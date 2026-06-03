# Skill — sql_executer

## Purpose
The execution layer. It takes a SQL query string and runs it against the live database, returning whatever the database gives back. It is intentionally thin — its only job is to execute safely and report results or errors.

## Responsibilities
1. Accept a raw SQL query string.
2. Run that query against the live database connection.
3. Return the result as a string.
4. Catch any execution failure and return a clear error message instead of crashing.

## Input
- **sql** — a raw SQL query string, typically produced by the retriever module.

## Output
- **result** — the data returned by the database as a string, or a descriptive error message if the query failed.

## Why It Matters
Separating execution from generation keeps the system robust. If a generated query is malformed or references something incorrectly, this module fails gracefully — it returns an error string that flows through the rest of the pipeline rather than halting the application. This means the user always gets feedback, never a blank crash.

## Key Concepts
- **Separation of concerns** — generating a query and running a query are different jobs handled by different modules.
- **Graceful error handling** — failures are caught and surfaced as readable messages.
- **Reusing a single connection** — it does not open its own connection; it borrows the one established by `sql_query`.

## Dependencies
- `sql_query` for the live database connection.

## Position In Pipeline
Receives SQL from `sql_retriever`. Hands the raw result to `generator_llm`.
