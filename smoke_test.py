from sql_query import schema
from sql_retriever import convert_to_sql
from sql_executer import execute_query
from generator_llm import generate_response

questions = [
    # Basic count
    "How many employees are in the database?",
    # Aggregation with join
    "What is the average salary per department?",
    # Filter condition
    "List all female employees hired before 1990.",
    # Complex join + ordering
    "Who are the top 3 highest paid employees right now?",
    # Edge case: non-existent concept
    "How many employees work in the Marketing department?",
    # Edge case: time-based ambiguity
    "Which department has the most managers assigned over all time?",
]

print("=" * 70)
print("SMOKE TEST — SQL RAG Pipeline")
print("=" * 70)

passed = 0
failed = 0

for i, query in enumerate(questions, 1):
    print(f"\n[Test {i}] {query}")
    print("-" * 70)
    try:
        sql = convert_to_sql(schema, query)
        print(f"SQL     : {sql}")

        result = execute_query(sql)
        print(f"Result  : {result}")

        answer = generate_response(query, result, schema)
        print(f"Answer  : {answer}")
        print("Status  : PASS")
        passed += 1
    except Exception as e:
        print(f"Error   : {e}")
        print("Status  : FAIL")
        failed += 1

print("\n" + "=" * 70)
print(f"RESULTS: {passed} passed, {failed} failed out of {len(questions)} tests")
print("=" * 70)
