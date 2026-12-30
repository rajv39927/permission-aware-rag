import sqlite3

db = sqlite3.connect("audit.db")
for row in db.execute("SELECT id, ts, user_id, query, chunk_ids FROM audit_log"):
    print(row)
db.close()