# Skill — sql_retriever

## Purpose
The "retrieval" brain of the pipeline. It translates a plain-English question into a valid, executable SQL query. This is the step that turns human intent into a precise database instruction.

## Responsibilities
1. Accept the database schema and a natural language question.
2. Construct a carefully worded prompt that frames the language model as a SQL expert.
3. Send that prompt to the language model (GPT-4o).
4. Return the raw SQL query string, stripped of any explanation or formatting.

## Inputs
- **schema** — the full database structure, so the model knows which tables and columns exist.
- **query** — the user's natural language question.

## Output
- **sql** — a single, raw SQL query string ready to be executed. No markdown, no backticks, no commentary.

## Prompt Rules
The prompt enforces strict behavior to keep results reliable:
- Return only the raw SQL — nothing else.
- Always add a row limit to queries that return data rows, to prevent oversized result sets.
- Never add a limit to aggregation-only queries such as counts, sums, or averages.

## Why It Matters
This is where most of the intelligence and most of the risk lives. A good schema-grounded prompt produces accurate queries; a vague one produces hallucinated columns or runaway result sets. The limit rule exists because an unbounded query once returned hundreds of thousands of rows and overwhelmed the downstream model — a concrete lesson baked into the prompt.

## Key Concepts
- **Natural Language to SQL (NL2SQL)** — the core translation task.
- **Schema grounding** — injecting the real schema so the model cannot invent tables.
- **Deterministic output** — the model runs at zero temperature for consistent, repeatable queries.
- **Prompt constraints** — rules that shape and bound the model's output.

## Dependencies
- `langchain-openai` for the language model wrapper.
- `langchain-core` for the prompt template and output parsing.
- `python-dotenv` to load the API key.

## Position In Pipeline
Receives the schema from `sql_query`. Hands its SQL output to `sql_executer`.
