import sqlite3
import time

db = sqlite3.connect("audit.db")

db.execute("""
CREATE TABLE IF NOT EXISTS audit_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT,
    user_id TEXT,
    tenant_id TEXT,
    query TEXT,
    chunk_ids TEXT
)
""")

db.execute(
    "INSERT INTO audit_log (ts, user_id, tenant_id, query, chunk_ids) VALUES (?, ?, ?, ?, ?)",
    (time.strftime("%Y-%m-%d %H:%M:%S"), "u-meera", "acme",
     "What is the CEO salary?", "acme-003-2,acme-003-1"),
)
db.commit()

for row in db.execute("SELECT id, ts, user_id, query, chunk_ids FROM audit_log"):
    print(row)

db.close()