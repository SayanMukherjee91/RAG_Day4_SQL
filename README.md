# SQL RAG — Natural Language SQL Query Assistant

A Retrieval-Augmented Generation (RAG) pipeline that lets users ask natural language questions about a SQL database and receive human-readable answers. Powered by LangChain, OpenAI GPT-4o, and Streamlit.

---

## Project Structure

```
RAG_Day4_SQL/
│
├── .env                  # OpenAI API key (never commit this)
├── db_config.py          # Database connection credentials
├── sql_query.py          # Connects to DB and loads schema
├── sql_retriever.py      # Converts natural language → SQL (GPT-4o)
├── sql_executer.py       # Executes SQL query on the database
├── generator_llm.py      # Converts SQL result → natural language answer (GPT-4o)
├── app.py                # Streamlit frontend — orchestrates the full pipeline
├── smoke_test.py         # Automated smoke tests (6 questions)
└── venv/                 # Python virtual environment
```

---

## Workflow

```
User Question (Natural Language)
        │
        ▼
┌─────────────────┐
│    app.py       │  ← Entry point (Streamlit UI)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  db_config.py   │  ← Provides: host, port, user, password, db name
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  sql_query.py   │  ← Connects to DB via SQLAlchemy + PyMySQL
│                 │     Exposes: db (connection), schema (table info)
└────────┬────────┘
         │
         ▼
┌──────────────────┐
│ sql_retriever.py │  ← Input:  schema + user question
│  (GPT-4o)        │     Output: raw SQL query string
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ sql_executer.py  │  ← Input:  SQL query string
│                  │     Output: raw database result
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│ generator_llm.py │  ← Input:  question + SQL result + schema
│  (GPT-4o)        │     Output: natural language answer
└────────┬─────────┘
         │
         ▼
  Final Answer displayed to user
```

---

## Database

| Field    | Value                          |
|----------|--------------------------------|
| Host     | relational.fel.cvut.cz         |
| Port     | 3306                           |
| Username | guest                          |
| Password | ctu-relational                 |
| Database | employee                       |
| Portal   | https://relational.fel.cvut.cz |

### Tables in `employee` database

| Table          | Description                              |
|----------------|------------------------------------------|
| `employees`    | emp_no, name, gender, birth/hire date    |
| `departments`  | dept_no, dept_name                       |
| `dept_emp`     | Employee ↔ department mapping            |
| `dept_manager` | Department managers with date range      |
| `salaries`     | Salary history per employee              |
| `titles`       | Job title history per employee           |

---

## Setup

```bash
# 1. Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1        # Windows
source venv/bin/activate           # Mac/Linux

# 2. Install dependencies
pip install python-dotenv openai langchain langchain-openai langchain-community pymysql streamlit

# 3. Add your OpenAI API key to .env
OPENAI_API_KEY=your_key_here

# 4. Configure database in db_config.py
DB_HOST, DB_PORT, DB_USER, DB_PASSWORD, DB_NAME
```

---

## Running the App

### Streamlit UI
```bash
streamlit run app.py
# Open: http://localhost:8501
```

### Smoke Tests
```bash
python smoke_test.py
```

---

## Module Responsibilities

| File               | Responsibility                                      |
|--------------------|-----------------------------------------------------|
| `db_config.py`     | Single source of truth for DB credentials           |
| `sql_query.py`     | DB connection + schema extraction only              |
| `sql_retriever.py` | NL → SQL conversion via LLM                        |
| `sql_executer.py`  | SQL execution against live DB                       |
| `generator_llm.py` | SQL result → natural language answer via LLM        |
| `app.py`           | Streamlit frontend — orchestrates the full pipeline |
| `smoke_test.py`    | Automated tests across basic, join, and edge cases  |
