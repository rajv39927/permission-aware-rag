import json

with open("corpus.json", "r", encoding="utf-8") as f:
    documents = json.load(f)

print("Loaded", len(documents), "documents")

user_role = "employee"
user_tenant = "acme"

for d in documents:
    if d["tenant_id"] == user_tenant and user_role in d["allowed_roles"]:
        print("CAN READ:", d["title"])
    else:
        print("BLOCKED: ", d["title"])