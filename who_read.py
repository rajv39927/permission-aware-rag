import sqlite3

doc_id = "acme-002"

db = sqlite3.connect("audit.db")
rows = db.execute(
    "SELECT ts, user_id, query FROM audit_log WHERE chunk_ids LIKE ?",
    ("%" + doc_id + "%",),
)

for row in rows:
    print(row)

db.close()