# =============================================================================
# db_config.py — Database Connection Configuration
# =============================================================================
# This file stores all the credentials and connection details required to
# connect to a SQL database. It is imported by sql_query.py at runtime.
#
# Fields:
#   DB_HOST     : Hostname or IP address of the database server
#   DB_PORT     : Port number the database listens on (default MySQL: 3306)
#   DB_USER     : Username for authenticating with the database
#   DB_PASSWORD : Password for the above user
#   DB_NAME     : Name of the specific database/schema to connect to
#
# Usage:
#   Update the values below to point to your own database before running
#   sql_query.py. No other file needs to be changed for a new connection.
# =============================================================================

# Public database portal: https://relational.fel.cvut.cz/
DB_HOST = "relational.fel.cvut.cz"
DB_PORT = 3306
DB_USER = "guest"
DB_PASSWORD = "ctu-relational"
DB_NAME = "employee"
