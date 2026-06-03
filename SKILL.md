# Skills & Concepts — SQL RAG Assistant

This document outlines the folder structure, workflow, and key skills and concepts applied in building this project.

---

## Folder Structure

The project follows a flat, single-directory layout where each file has exactly one responsibility. There are no subdirectories for source code — the modularity is enforced through file naming and import boundaries rather than folder nesting.

```
RAG_Day4_SQL/
│
├── .env                  → Secrets only. Holds the OpenAI API key. Never committed to version control.
├── db_config.py          → Database credentials and connection parameters. The only file to edit when switching databases.
├── sql_query.py          → Establishes the database connection and extracts the full schema. Exposes two objects: the live connection and the schema string.
├── sql_retriever.py      → Takes the schema and a natural language question, returns a raw SQL query string. Uses GPT-4o.
├── sql_executer.py       → Takes a SQL query string, runs it against the live database, returns the result.
├── generator_llm.py      → Takes the original question, the SQL result, and the schema, returns a natural language answer. Uses GPT-4o.
├── app.py                → Streamlit web UI. Wires all modules together into a single interactive pipeline.
├── smoke_test.py         → Runs 6 predefined questions through the full pipeline and reports pass/fail for each.
├── README.md             → Technical documentation: setup, usage, and module reference.
├── SKILL.md              → This file. Describes structure, workflow, and concepts.
└── venv/                 → Python virtual environment. Contains all installed dependencies. Not committed to version control.
```

---

## Workflow

The pipeline is linear — each step depends on the output of the previous one. There are no branches or loops in the happy path.

**Step 1 — User Input**
The user types a natural language question into the Streamlit text input field and clicks the Ask button. This is the only entry point into the pipeline.

**Step 2 — Load Configuration**
The app reads database credentials from `db_config.py` (hostname, port, username, password, database name). This file is the single source of truth for connection settings and is the only file that needs to change when pointing to a different database.

**Step 3 — Connect and Load Schema**
`sql_query.py` uses the credentials to establish a live connection to the MariaDB database via SQLAlchemy and PyMySQL. It then fetches the full schema — table definitions, column types, foreign key relationships, and sample rows. This schema is passed downstream to give the LLM full context about the database structure.

**Step 4 — Natural Language to SQL**
`sql_retriever.py` receives the schema and the user's question. It constructs a prompt that instructs GPT-4o to act as a SQL expert and generate a valid, executable SQL query. The model is given strict rules: return only the raw query, always add a LIMIT clause for row-returning queries, and never include markdown or explanation.

**Step 5 — Execute SQL**
`sql_executer.py` takes the generated SQL string and runs it directly against the live database. It returns the raw result as a string. If the query fails, it returns a descriptive error message instead of crashing.

**Step 6 — Generate Natural Language Answer**
`generator_llm.py` receives three inputs: the original question, the raw SQL result, and the schema. It sends all three to GPT-4o with instructions to act as a data analyst and compose a clear, concise answer in plain English. The schema is included so the model understands the meaning of column names and relationships.

**Step 7 — Display to User**
The Streamlit UI presents the results in three sections: the generated SQL (expanded by default), the raw database result (collapsed by default), and the final natural language answer highlighted in green.

---

## 1. Retrieval-Augmented Generation (RAG)

RAG is an AI design pattern where external knowledge is retrieved and injected into a language model's context before generating a response. In this project, the "retrieval" step is fetching live data from a SQL database rather than a vector store. The LLM never guesses — it always works with real, retrieved data.

---

## 2. Natural Language to SQL (NL2SQL)

The ability to translate a plain English question into a syntactically valid SQL query using a language model. This requires the LLM to understand:
- The structure of relational tables
- Relationships between tables (foreign keys, joins)
- Aggregation, filtering, and ordering logic
- Edge cases like missing data or ambiguous questions

---

## 3. LangChain Framework

LangChain is used to compose the pipeline in a modular, chain-based architecture. Key components used:
- **PromptTemplate** — structures the input to the LLM with schema and question
- **ChatOpenAI** — wraps the OpenAI API for chat-based completions
- **StrOutputParser** — extracts plain string output from the LLM response
- **SQLDatabase** — connects to a relational database and exposes schema and query execution

---

## 4. Prompt Engineering

Crafting precise instructions for the LLM to produce reliable outputs. Techniques applied:
- Injecting database schema into the prompt for grounding
- Instructing the model to return only raw SQL with no markdown or explanation
- Adding rules (e.g. LIMIT clause) to constrain output and prevent token overflows
- Separating the SQL generation prompt from the answer generation prompt

---

## 5. Modular Code Architecture

The project is deliberately split into single-responsibility modules:
- Configuration is isolated from logic
- Each transformation step (NL → SQL → result → answer) lives in its own file
- Modules expose clean interfaces that can be imported independently
- This makes each component testable, replaceable, and easy to reason about

---

## 6. Relational Database Concepts

Working with a real-world relational database (MariaDB/MySQL) requires understanding:
- Table schemas and data types
- Primary and foreign key relationships
- Multi-table JOINs
- Aggregation functions (COUNT, AVG, SUM)
- Date-based filtering and range queries
- Connection URIs and database drivers (SQLAlchemy + PyMySQL)

---

## 7. Large Language Model (LLM) Integration

Practical use of OpenAI's GPT-4o via API:
- Managing API keys securely via environment variables
- Understanding token limits and rate limits
- Using temperature=0 for deterministic, consistent SQL output
- Separating retrieval LLM (sql_retriever) from generation LLM (generator_llm) for clear separation of concerns

---

## 8. Environment & Secrets Management

- Storing sensitive credentials (API keys, DB passwords) in a `.env` file
- Loading secrets at runtime using `python-dotenv`
- Keeping configuration (db_config.py) separate from secrets (.env)
- Understanding what should never be committed to version control

---

## 9. Streamlit for Rapid UI Development

Building a functional web interface without frontend expertise:
- Accepting user input via text fields
- Triggering backend pipeline on button click
- Displaying structured output (SQL, raw results, final answer) in a clean layout
- Using spinners and expanders for progressive disclosure of pipeline steps

---

## 10. Testing & Edge Case Handling

- Writing smoke tests to validate the full pipeline end-to-end
- Designing test cases that cover basic queries, aggregations, joins, and edge cases
- Identifying and fixing failure modes (e.g. token overflow from unbounded result sets)
- Using error handling to surface informative messages instead of silent failures
