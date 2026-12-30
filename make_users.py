import json

users = [
    {"user_id": "u-asha", "name": "Asha", "tenant_id": "acme", "roles": ["employee"]},
    {"user_id": "u-ravi", "name": "Ravi", "tenant_id": "acme", "roles": ["employee", "manager"]},
    {"user_id": "u-meera", "name": "Meera", "tenant_id": "acme", "roles": ["hr"]},
    {"user_id": "u-john", "name": "John", "tenant_id": "globex", "roles": ["employee"]},
    {"user_id": "u-lena", "name": "Lena", "tenant_id": "globex", "roles": ["employee", "manager"]},
    {"user_id": "u-omar", "name": "Omar", "tenant_id": "globex", "roles": ["hr"]},
]

with open("users.json", "w", encoding="utf-8") as f:
    json.dump(users, f, indent=2)

print("Saved", len(users), "users")
for u in users:
    print(u["user_id"], "-", u["name"], "-", u["tenant_id"], "-", u["roles"])