from typing import List, Optional, Tuple

def apply_rbac_if_needed(sql: str, params: list, allowed_ids, requires_employee_filter: bool):
    if not requires_employee_filter:
        return sql, params

    if allowed_ids is None:
        return sql, params

    placeholders = ",".join(["?"] * len(allowed_ids))
    wrapped_sql = f"SELECT * FROM ({sql}) AS _x WHERE employee_id IN ({placeholders})"
    return wrapped_sql, params + allowed_ids
