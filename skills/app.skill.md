# Skill — app

## Purpose
The user-facing entry point and orchestrator. It provides a web interface built with Streamlit and wires together every backend module into a single, end-to-end flow. This is the file that is actually run to use the project.

## Responsibilities
1. Render a web page with a title, a description, and a text input for the user's question.
2. On button click, pass the question through the full backend pipeline in order.
3. Display each stage of the pipeline — the generated SQL, the raw database result, and the final answer.
4. Validate input and show a warning if the question is empty.

## Inputs
- **User question** — typed into the text field on the web page.

## Outputs
Three pieces of information shown on the page:
- The generated SQL query (shown by default).
- The raw database result (collapsed by default for the curious).
- The final natural language answer (highlighted prominently).

## Pipeline Orchestration
This module calls the backend modules in strict sequence:
1. Imports the schema from `sql_query`.
2. Calls `sql_retriever` to turn the question into SQL.
3. Calls `sql_executer` to run that SQL.
4. Calls `generator_llm` to turn the result into a readable answer.

## Why It Matters
Everything else in the project is a building block; this is where the blocks come together into a product someone can use. By exposing each intermediate step — SQL, raw result, final answer — it also serves as a transparent, educational view into how a RAG-over-SQL system actually works, which builds user trust.

## Key Concepts
- **Orchestration** — coordinating independent modules into one coherent workflow.
- **Progressive disclosure** — showing intermediate steps in expandable sections so the interface stays clean but nothing is hidden.
- **Rapid UI development** — building a functional interface with minimal code using Streamlit.
- **User feedback** — spinners during processing and input validation for empty questions.

## Dependencies
- `streamlit` for the web interface.
- `sql_query`, `sql_retriever`, `sql_executer`, and `generator_llm` for the pipeline.

## Position In Pipeline
The top-level coordinator. It sits above all other modules and drives them in order from user question to final displayed answer.
