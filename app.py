
import pandas as pd
from sql_engine.sql_generator import generate_sql
from sql_engine.validator import validate_sql

def main():
    schema = """
    TABLE sales_data(order_id, order_date, customer_id, product, category, revenue, region)
    """

    question = input("Ask a business question: ").strip()
    sql = generate_sql(question, schema)

    print("\nGenerated SQL:\n", sql)

    ok, reason = validate_sql(sql)
    if not ok:
        print("\nBlocked SQL:", reason)
        return

    print("\n✅ SQL Passed Validation. Ready to execute against Snowflake or local dataset.")

if __name__ == "__main__":
    main()