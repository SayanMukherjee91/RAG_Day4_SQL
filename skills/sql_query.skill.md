# Skill — sql_query

## Purpose
The foundation module of the pipeline. It is responsible for establishing the connection to the SQL database and extracting its schema. Every other module that touches the database depends on what this file exposes.

## Responsibilities
This module does exactly three things and nothing more:
1. Reads database credentials from the configuration module (`db_config`).
2. Connects to the SQL database using SQLAlchemy with the PyMySQL driver.
3. Fetches the full database schema — table definitions, column types, primary and foreign keys, and a few sample rows from each table.

## Inputs
- Database connection parameters: hostname, port, username, password, and database name. These are not passed as arguments — they are imported from the configuration module.

## Outputs
The module exposes two objects for the rest of the project to import:
- **db** — the live database connection instance. Used to run queries.
- **schema** — a string describing the entire database structure. Used to give the language models context.

## Why It Matters
The schema is the single most important piece of context in a Natural-Language-to-SQL system. Without an accurate schema, the language model cannot know what tables and columns exist, so it would hallucinate queries. By centralizing connection and schema extraction here, the rest of the pipeline stays clean and never has to worry about how the database is reached.

## Key Concepts
- **Connection URI** — a single string that encodes the driver, credentials, host, port, and database name.
- **Schema introspection** — automatically reading the structure of a database rather than hardcoding it.
- **Single source of truth** — only this file connects to the database; everyone else reuses its connection.

## Dependencies
- `db_config` for credentials.
- `langchain-community` for the database utility.
- `pymysql` as the underlying database driver.

## Consumed By
- `sql_executer` imports the live connection to run queries.
- `sql_retriever`, `generator_llm`, and `app` all use the exported schema.
