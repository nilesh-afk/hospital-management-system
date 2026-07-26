from dataclasses import dataclass, field
from typing import Optional

@dataclass
class User:
    id: Optional[int]
    username: str
    password_hash: str
    salt: str
    role: str
    full_name: str
    email: Optional[str] = None
    created_at: Optional[str] = None
