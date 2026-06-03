# =============================================================================
# sql_retriever.py — Natural Language to SQL Converter
# =============================================================================
# This file is responsible for converting a natural language query into a
# valid SQL query using OpenAI's GPT-4.5 model.
#
# Function:
#   convert_to_sql(schema, query)
#       Inputs:
#         schema (str) : The full database schema (table definitions + samples)
#         query  (str) : A natural language question from the user
#       Output:
#         sql    (str) : A raw, executable SQL query string
#
# The LLM is instructed to return only the SQL query — no explanation,
# no markdown formatting, no code blocks.
#
# Usage:
#   from sql_retriever import convert_to_sql
#   sql = convert_to_sql(schema, "How many employees are in the Sales dept?")
# =============================================================================

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

_llm = ChatOpenAI(model="gpt-4o", temperature=0)

_prompt = PromptTemplate.from_template("""
You are a SQL expert. Given the database schema below, write a SQL query to answer the user's question.
Return ONLY the raw SQL query — no explanation, no markdown, no backticks.

Rules:
- Always add LIMIT 50 to queries that return rows of data (SELECT without aggregation).
- Do NOT add LIMIT to COUNT, SUM, AVG, or other aggregation-only queries.

Schema:
{schema}

Question: {query}

SQL Query:
""")

_chain = _prompt | _llm | StrOutputParser()


def convert_to_sql(schema: str, query: str) -> str:
    return _chain.invoke({"schema": schema, "query": query})
