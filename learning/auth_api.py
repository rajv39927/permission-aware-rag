import json
import time
import jwt
from fastapi import FastAPI, HTTPException

SECRET = "change-me-to-a-long-random-string"

with open("users.json", "r", encoding="utf-8") as f:
    users = json.load(f)

app = FastAPI()


@app.get("/login")
def login(user_id: str):
    for u in users:
        if u["user_id"] == user_id:
            payload = {
                "user_id": u["user_id"],
                "tenant_id": u["tenant_id"],
                "roles": u["roles"],
                "exp": int(time.time()) + 3600,
            }
            token = jwt.encode(payload, SECRET, algorithm="HS256")
            return {"token": token}
    raise HTTPException(status_code=401, detail="Unknown user")