def validate_sql(sql: str):
    """
    Basic SQL guardrails:
    - block destructive statements
    - block multi-statement SQL
    """
    blocked = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]
    upper = sql.upper()

    if ";" in sql.strip()[:-1]:
        return False, "Multi-statement SQL is not allowed."

    for word in blocked:
        if word in upper:
            return False, f"Blocked keyword detected: {word}"

    return True, "OK"