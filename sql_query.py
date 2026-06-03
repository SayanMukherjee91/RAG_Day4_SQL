# =============================================================================
# sql_query.py — Database Connection and Schema Fetcher
# =============================================================================
# This file is responsible for exactly three things:
#   1. Reading database credentials from db_config.py
#   2. Connecting to the specified SQL database using SQLAlchemy + PyMySQL
#   3. Fetching the full database schema (table structures + sample rows)
#
# It exposes two objects for use by other modules:
#   db     : The live SQLDatabase connection instance
#   schema : The full schema string (table definitions + sample rows)
#
# Usage:
#   Import in other files as:
#     from sql_query import db, schema
# =============================================================================

from langchain_community.utilities import SQLDatabase
from db_config import DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME

connection_uri = f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

db = SQLDatabase.from_uri(connection_uri)
schema = db.get_table_info()
