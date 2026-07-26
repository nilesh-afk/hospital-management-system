from dataclasses import dataclass
from typing import Optional

@dataclass
class Prescription:
    id: Optional[int]
    patient_id: str
    tablet_name: str
    reference_no: str
    dose: str
    no_of_tablets: int
    lot_no: str
    issue_date: str
    exp_date: str
    daily_dose: str
    side_effects: str
    blood_pressure: str
    storage_advice: str
    doctor_name: Optional[str] = None
    notes: Optional[str] = None
    created_at: Optional[str] = None
