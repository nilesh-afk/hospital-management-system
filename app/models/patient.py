from dataclasses import dataclass
from typing import Optional

@dataclass
class Patient:
    id: Optional[int]
    patient_id: str
    name: str
    dob: str
    gender: str
    phone: str
    blood_group: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    emergency_contact: Optional[str] = None
    created_at: Optional[str] = None
