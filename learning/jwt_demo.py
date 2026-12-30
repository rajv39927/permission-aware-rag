import time
import jwt

SECRET = "change-me-to-a-long-random-string"

payload = {
    "user_id": "u-ravi",
    "tenant_id": "acme",
    "roles": ["employee", "manager"],
    "exp": int(time.time()) + 3600,
}

token = jwt.encode(payload, SECRET, algorithm="HS256")
print("TOKEN:", token)

decoded = jwt.decode(token, SECRET, algorithms=["HS256"])
print("DECODED:", decoded)
#print(jwt.decode(token, options={"verify_signature": False}))