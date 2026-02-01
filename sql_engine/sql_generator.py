import os
from dotenv import load_dotenv

load_dotenv()

def generate_sql(question: str, schema: str) -> str:
    """
    Stub generator:
    - If OPENAI_API_KEY is set, you can wire it to OpenAI.
    - Otherwise, returns a simple heuristic SQL for demo.
    """
    # Simple demo fallback (no API call required)
    q = question.lower()

    if "monthly" in q and "revenue" in q:
        return (
            "SELECT DATE_TRUNC('month', order_date) AS month, SUM(revenue) AS total_revenue "
            "FROM sales_data GROUP BY 1 ORDER BY 1;"
        )

    if "top" in q and "product" in q:
        return (
            "SELECT product, SUM(revenue) AS total_revenue "
            "FROM sales_data GROUP BY product ORDER BY total_revenue DESC LIMIT 5;"
        )

    return "SELECT * FROM sales_data LIMIT 10;"