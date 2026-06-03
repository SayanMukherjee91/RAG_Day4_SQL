# =============================================================================
# sql_executer.py — SQL Query Executor
# =============================================================================
# This file is responsible for executing a SQL query against the connected
# database and returning the results.
#
# Function:
#   execute_query(sql)
#       Input:
#         sql    (str) : A raw SQL query string to execute
#       Output:
#         result (str) : Query results returned by the database,
#                        or an error message if execution fails
#
# The database connection is imported from sql_query.py which handles
# credentials and connection setup.
#
# Usage:
#   from sql_executer import execute_query
#   result = execute_query("SELECT COUNT(*) FROM employees;")
# =============================================================================

from sql_query import db


def execute_query(sql: str) -> str:
    try:
        return db.run(sql)
    except Exception as e:
        return f"Error executing query: {e}"
