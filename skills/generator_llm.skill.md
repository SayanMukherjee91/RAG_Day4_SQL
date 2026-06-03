# Skill — generator_llm

## Purpose
The "generation" half of the RAG pattern. It takes raw database output — which is often a terse list of numbers and strings — and turns it into a clear, conversational answer that directly addresses the user's original question.

## Responsibilities
1. Accept the original question, the raw SQL result, and the database schema.
2. Construct a prompt that frames the language model as a helpful data analyst.
3. Send all three inputs to the language model (GPT-4o).
4. Return a natural language answer.

## Inputs
- **query** — the user's original natural language question.
- **sql_result** — the raw result returned by the database.
- **schema** — the database structure, used so the model understands what column names and relationships actually mean.

## Output
- **response** — a clear, concise answer written in plain English.

## Why It Matters
Raw query results are not user-friendly. A result like a bare number or a tuple of values means little on its own. This module closes the loop by interpreting that data in the context of the question that was asked, producing an answer a non-technical person can read and trust. Including the schema lets the model explain results using meaningful names rather than cryptic column identifiers.

## Key Concepts
- **Retrieval-Augmented Generation** — the model generates its answer grounded in retrieved, real data rather than from memory.
- **Context fusion** — combining question, data, and schema into one coherent response.
- **Role prompting** — instructing the model to behave like a data analyst for an appropriate tone and clarity.

## Dependencies
- `langchain-openai` for the language model wrapper.
- `langchain-core` for the prompt template and output parsing.
- `python-dotenv` to load the API key.

## Position In Pipeline
The final processing step. Receives the raw result from `sql_executer` and the schema from `sql_query`, and produces the answer that `app` displays.
