from typing import List, Optional
from app.repositories.patient_repository import PatientRepository
from app.models.patient import Patient
from app.validators.validators import validate_patient_data
from app.utilities.security import sanitize_input
from app.utilities.logger import log_audit
from app.services.auth_service import AuthService

class PatientService:
    def __init__(self, patient_repo: PatientRepository):
        self.patient_repo = patient_repo

    def register_patient(self, data: dict) -> Patient:
        validate_patient_data(data)

        patient = Patient(
            id=None,
            patient_id=sanitize_input(data["patient_id"]),
            name=sanitize_input(data["name"]),
            dob=sanitize_input(data["dob"]),
            gender=sanitize_input(data["gender"]),
            phone=sanitize_input(data["phone"]),
            email=sanitize_input(data.get("email", "")),
            address=sanitize_input(data.get("address", "")),
            emergency_contact=sanitize_input(data.get("emergency_contact", "")),
            blood_group=sanitize_input(data.get("blood_group", "N/A"))
        )

        existing = self.patient_repo.find_by_id(patient.patient_id)
        if existing:
            self.patient_repo.update(patient)
            action = "UPDATE_PATIENT"
        else:
            self.patient_repo.add(patient)
            action = "CREATE_PATIENT"

        user = AuthService.get_current_user()
        username = user.username if user else "SYSTEM"
        log_audit(username, action, f"Patient ID: {patient.patient_id}")
        return patient

    def remove_patient(self, patient_id: str) -> bool:
        success = self.patient_repo.delete(patient_id)
        if success:
            user = AuthService.get_current_user()
            username = user.username if user else "SYSTEM"
            log_audit(username, "DELETE_PATIENT", f"Patient ID: {patient_id}")
        return success

    def get_patient(self, patient_id: str) -> Optional[Patient]:
        return self.patient_repo.find_by_id(patient_id)

    def list_all(self) -> List[Patient]:
        return self.patient_repo.get_all()

    def search_patients(self, query: str) -> List[Patient]:
        return self.patient_repo.search(query)
