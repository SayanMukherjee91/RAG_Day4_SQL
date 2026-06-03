# Skill — db_config

## Purpose
The configuration module. It holds every detail needed to locate and authenticate with the SQL database in one place. It contains no logic — it is pure configuration, deliberately separated from the code that uses it.

## Responsibilities
1. Store the database connection parameters as named values.
2. Serve as the single place to edit when pointing the project at a different database.
3. Document the source of the public database for reference.

## What It Holds
- **Hostname** — the address of the database server.
- **Port** — the network port the database listens on.
- **Username** — the account used to authenticate.
- **Password** — the credential for that account.
- **Database name** — the specific database (schema) to connect to.

## Why It Matters
Keeping configuration apart from code is a core software practice. Because all connection details live here, switching to a new database requires editing exactly one file — no logic anywhere else changes. The `sql_query` module imports these values and assembles the connection from them, so this file is effectively the project's control panel for the data source.

## Configuration vs Secrets
This project draws a deliberate line:
- **db_config** holds non-secret connection settings for a public, read-only database, so the values can live in plain sight.
- The **.env** file holds true secrets such as the OpenAI API key and is kept separate and out of version control.

For a private database, the password would belong in `.env` rather than here.

## Key Concepts
- **Separation of configuration from logic** — settings change without touching code.
- **Single source of truth** — one file defines how the database is reached.
- **Configuration vs secrets** — knowing which values are safe to expose and which must be hidden.

## Consumed By
- `sql_query` imports every value here to build the database connection.

## Position In Pipeline
The very first link. Before any connection or query happens, this file supplies the coordinates that make the database reachable.
