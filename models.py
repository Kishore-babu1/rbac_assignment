from pydantic import BaseModel

# Pydantic model for API requests
class QueryInput(BaseModel):
    user_id: int
    question: str


# RBAC table (trusted)
RBAC = {
    401: {"category": 4, "allowed_ids": None},
    301: {"category": 3, "allowed_ids": [301, 201, 101, 102]},
    302: {"category": 3, "allowed_ids": [302, 202, 103, 104]},
    201: {"category": 2, "allowed_ids": [201, 101, 102]},
    202: {"category": 2, "allowed_ids": [202, 103, 104]},
    101: {"category": 1, "allowed_ids": [101]},
    102: {"category": 1, "allowed_ids": [102]},
    103: {"category": 1, "allowed_ids": [103]},
    104: {"category": 1, "allowed_ids": [104]},
}
