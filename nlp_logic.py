from fastapi import HTTPException
from typing import Tuple, List, Any
from database import get_conn
from fuzzy_utils import fuzzy_match_from_db

def nl_to_sql(nl: str, user_id: int) -> Tuple[str, List[Any], bool]:
    text = nl.lower().strip()

    # --- Example mappings ---
    if "most leaves" in text:
        return (
            "SELECT employee_id, emp_name, leave_days FROM leaves_table "
            "WHERE month = ? ORDER BY leave_days DESC LIMIT 1",
            ["2025-01"],
            True
        )

    if "employees under" in text:
        import re
        m = re.search(r"employees under (.+)", text)
        if not m:
            raise HTTPException(400, "Manager name missing")

        manager_raw = m.group(1).strip()
        manager_name = fuzzy_match_from_db("SELECT emp_name FROM cmn_employee_view", manager_raw)
        if not manager_name:
            raise HTTPException(400, "Manager not found")

        conn = get_conn()
        row = conn.execute("SELECT employee_id FROM cmn_employee_view WHERE emp_name = ?", (manager_name,)).fetchone()
        conn.close()

        return (
            "SELECT employee_id, emp_name FROM cmn_employee_view WHERE manager_id = ?",
            [row[0]],
            True
        )

    # fallback
    raise HTTPException(400, "Query not recognized")
