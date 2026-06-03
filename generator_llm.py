# =============================================================================
# generator_llm.py — Natural Language Response Generator
# =============================================================================
# This file is responsible for converting raw SQL query results into a
# clear, human-readable natural language response using GPT-4.5.
#
# Function:
#   generate_response(query, sql_result, schema)
#       Inputs:
#         query      (str) : The original natural language question from user
#         sql_result (str) : The raw result returned by the SQL database
#         schema     (str) : The database schema for additional context
#       Output:
#         response   (str) : A clear, conversational answer in natural language
#
# The LLM uses all three inputs to produce an accurate and context-aware
# response — understanding what was asked, what the data contains, and
# how the tables relate to each other.
#
# Usage:
#   from generator_llm import generate_response
#   answer = generate_response(query, sql_result, schema)
# =============================================================================

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

_llm = ChatOpenAI(model="gpt-4o", temperature=0)

_prompt = PromptTemplate.from_template("""
You are a helpful data analyst. A user asked a question about a database.
Based on the database schema, the question, and the SQL query result provided below,
write a clear and concise natural language answer.

Database Schema:
{schema}

User Question:
{query}

SQL Query Result:
{sql_result}

Answer:
""")

_chain = _prompt | _llm | StrOutputParser()


def generate_response(query: str, sql_result: str, schema: str) -> str:
    return _chain.invoke({"query": query, "sql_result": sql_result, "schema": schema})
