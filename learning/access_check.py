import json

with open("users.json", "r", encoding="utf-8") as f:
    users = json.load(f)

with open("corpus.json", "r", encoding="utf-8") as f:
    documents = json.load(f)


def can_read(user, doc):
    if user["tenant_id"] != doc["tenant_id"]:
        return False
    for role in user["roles"]:
        if role in doc["allowed_roles"]:
            return True
    return False


for u in users:
    readable = []
    for d in documents:
        if can_read(u, d):
            readable.append(d["doc_id"])
    print(u["name"], "->", readable)