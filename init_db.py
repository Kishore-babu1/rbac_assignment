from database import get_conn

def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""CREATE TABLE IF NOT EXISTS cmn_employee_view (
        employee_id INTEGER PRIMARY KEY,
        emp_name TEXT,
        manager_id INTEGER
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS leaves_table (
        employee_id INTEGER,
        emp_name TEXT,
        leave_days INTEGER,
        month TEXT
    )""")

    # sample seed data
    cur.executemany("""
    INSERT OR REPLACE INTO cmn_employee_view VALUES (?, ?, ?)
    """, [
        (201, "Lokesh", 301),
        (101, "Rithika", 201),
        (102, "Suma", 201),
    ])

    cur.executemany("""
    INSERT INTO leaves_table VALUES (?, ?, ?, ?)
    """, [
        (101, "Rithika", 2, "2025-01"),
        (102, "Suma", 5, "2025-01"),
        (201, "Lokesh", 1, "2025-01"),
    ])

    conn.commit()
    conn.close()

# Execute on import
init_db()
