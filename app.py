# =============================================================================
# app.py — Streamlit Frontend for SQL RAG Assistant
# =============================================================================
# This file provides a web-based UI using Streamlit. It takes a natural
# language question from the user and passes it through the full backend
# pipeline:
#   1. sql_retriever.py  → Converts question to SQL
#   2. sql_executer.py   → Executes SQL on the database
#   3. generator_llm.py  → Converts result to natural language answer
#
# Usage:
#   streamlit run app.py
# =============================================================================

import streamlit as st
from sql_query import schema
from sql_retriever import convert_to_sql
from sql_executer import execute_query
from generator_llm import generate_response

st.set_page_config(page_title="SQL RAG", page_icon="🗄️", layout="centered")

st.title("SQL RAG")
st.caption("Ask natural language questions about the employee database.")

query = st.text_input("Enter your question:", placeholder="e.g. Who are the top 5 highest paid employees?")

if st.button("Ask", use_container_width=True):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Converting to SQL..."):
            sql = convert_to_sql(schema, query)

        with st.expander("Generated SQL", expanded=True):
            st.code(sql, language="sql")

        with st.spinner("Executing query..."):
            sql_result = execute_query(sql)

        with st.expander("Raw Database Result", expanded=False):
            st.text(sql_result)

        with st.spinner("Generating answer..."):
            answer = generate_response(query, sql_result, schema)

        st.subheader("Answer")
        st.success(answer)
