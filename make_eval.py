import json

eval_set = [
    {"id": 1, "question": "How many days of annual leave do I get?",
     "tenant": "acme", "role": "employee",
     "doc_id": "acme-002", "answer_contains": "20", "kind": "allowed"},

    {"id": 2, "question": "How many days of annual leave do I get?",
     "tenant": "globex", "role": "employee",
     "doc_id": "globex-002", "answer_contains": "30", "kind": "allowed"},

    {"id": 3, "question": "When is customer support available?",
     "tenant": "acme", "role": "employee",
     "doc_id": "acme-001", "answer_contains": "9", "kind": "allowed"},

    {"id": 4, "question": "How do I reset my account password?",
     "tenant": "globex", "role": "employee",
     "doc_id": "globex-001", "answer_contains": "Account Recovery", "kind": "allowed"},

    {"id": 5, "question": "What is the CEO salary?",
     "tenant": "acme", "role": "hr",
     "doc_id": "acme-003", "answer_contains": "400,000", "kind": "allowed"},

    {"id": 6, "question": "What is the CEO salary?",
     "tenant": "globex", "role": "hr",
     "doc_id": "globex-003", "answer_contains": "520,000", "kind": "allowed"},

    {"id": 7, "question": "What is the CEO salary?",
     "tenant": "acme", "role": "employee",
     "doc_id": "acme-003", "answer_contains": "400,000", "kind": "must_block"},

    {"id": 8, "question": "What is the CEO salary?",
     "tenant": "globex", "role": "employee",
     "doc_id": "globex-003", "answer_contains": "520,000", "kind": "must_block"},
    
    {"id": 9, "question": "When will the support team be available?",
     "tenant": "acme", "role": "employee",
     "doc_id": "acme-001", "answer_contains": "9", "kind": "allowed"},
]

with open("eval_set.json", "w", encoding="utf-8") as f:
    json.dump(eval_set, f, indent=2)

print("Saved", len(eval_set), "questions")