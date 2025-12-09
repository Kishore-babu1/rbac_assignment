from rapidfuzz import fuzz, process
from database import get_conn

FUZZY_THRESHOLD = 70

def fuzzy_match_from_db(column_query: str, input_name: str):
    conn = get_conn()
    rows = conn.execute(column_query).fetchall()
    conn.close()

    candidates = [row[0] for row in rows]
    if not candidates:
        return None

    match = process.extractOne(input_name, candidates, scorer=fuzz.WRatio)
    if match and match[1] >= FUZZY_THRESHOLD:
        return match[0]

    return None
