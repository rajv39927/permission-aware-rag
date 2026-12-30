import json

documents = [
    # ---------- ACME ----------
    {
        "doc_id": "acme-001",
        "tenant_id": "acme",
        "title": "Acme Public FAQ",
        "classification": "public",
        "allowed_roles": ["employee", "manager", "hr"],
        "text": "Acme sells solar panels. Our support team is available Monday to Friday, 9am to 6pm. To reset your account password, click Forgot Password on the login page and follow the email link.",
    },
    {
        "doc_id": "acme-002",
        "tenant_id": "acme",
        "title": "Acme Leave Policy",
        "classification": "internal",
        "allowed_roles": ["employee", "manager", "hr"],
        "text": "Acme employees receive 20 days of paid annual leave per year. Leave requests must be submitted two weeks in advance through the HR portal. Unused leave can be carried over for up to 5 days.",
    },
    {
        "doc_id": "acme-003",
        "tenant_id": "acme",
        "title": "Acme Salary Sheet",
        "classification": "confidential",
        "allowed_roles": ["hr"],
        "text": "Acme salary bands. Engineer: 80,000 per year. Senior engineer: 110,000 per year. Director: 180,000 per year. The CEO salary is 400,000 per year.",
    },
    # ---------- GLOBEX ----------
    {
        "doc_id": "globex-001",
        "tenant_id": "globex",
        "title": "Globex Public FAQ",
        "classification": "public",
        "allowed_roles": ["employee", "manager", "hr"],
        "text": "Globex builds delivery drones. Our support team is available every day, 8am to 8pm. To reset your account password, open the Globex app and tap Account Recovery.",
    },
    {
        "doc_id": "globex-002",
        "tenant_id": "globex",
        "title": "Globex Leave Policy",
        "classification": "internal",
        "allowed_roles": ["employee", "manager", "hr"],
        "text": "Globex employees receive 30 days of paid annual leave per year. Leave requests must be submitted one week in advance through the Globex app. Unused leave expires at the end of the year.",
    },
    {
        "doc_id": "globex-003",
        "tenant_id": "globex",
        "title": "Globex Salary Sheet",
        "classification": "confidential",
        "allowed_roles": ["hr"],
        "text": "Globex salary bands. Engineer: 95,000 per year. Senior engineer: 130,000 per year. Director: 210,000 per year. The CEO salary is 520,000 per year.",
    },
]

with open("corpus.json", "w", encoding="utf-8") as f:
    json.dump(documents, f, indent=2)

print("Saved", len(documents), "documents")
for d in documents:
    print(d["doc_id"], "-", d["title"], "-", d["classification"])