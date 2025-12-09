from fastapi import FastAPI, HTTPException
from database import get_conn
from models import QueryInput, RBAC
from nlp_logic import nl_to_sql
from rbac import apply_rbac_if_needed

app = FastAPI(title="Text-to-SQL Modular App")

@app.post("/nlq")
def nlq_api(payload: QueryInput):
    user_id = payload.user_id
    question = payload.question

    if user_id not in RBAC:
        raise HTTPException(400, "Invalid user_id")

    allowed_ids = RBAC[user_id]["allowed_ids"]

    # Convert NL → SQL
    sql, params, requires_filter = nl_to_sql(question, user_id)

    # Apply RBAC filter
    final_sql, final_params = apply_rbac_if_needed(sql, params, allowed_ids, requires_filter)

    # Execute
    conn = get_conn()
    cur = conn.cursor()
    cur.execute(final_sql, final_params)
    rows = [dict(r) for r in cur.fetchall()]
    conn.close()

    return {
        "question": question,
        "sql": final_sql,
        "params": final_params,
        "rows": rows
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
