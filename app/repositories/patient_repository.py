from typing import Optional, List
from app.database.db_manager import DatabaseManager
from app.models.patient import Patient

class PatientRepository:
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def add(self, patient: Patient) -> int:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO patients (patient_id, name, dob, gender, phone, email, address, emergency_contact, blood_group)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (patient.patient_id, patient.name, patient.dob, patient.gender,
                 patient.phone, patient.email, patient.address, patient.emergency_contact, patient.blood_group)
            )
            conn.commit()
            return cursor.lastrowid

    def update(self, patient: Patient) -> bool:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                UPDATE patients 
                SET name = ?, dob = ?, gender = ?, phone = ?, email = ?, address = ?, emergency_contact = ?, blood_group = ?
                WHERE patient_id = ?;
                """,
                (patient.name, patient.dob, patient.gender, patient.phone,
                 patient.email, patient.address, patient.emergency_contact, patient.blood_group, patient.patient_id)
            )
            conn.commit()
            return cursor.rowcount > 0

    def delete(self, patient_id: str) -> bool:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM patients WHERE patient_id = ?;", (patient_id,))
            conn.commit()
            return cursor.rowcount > 0

    def find_by_id(self, patient_id: str) -> Optional[Patient]:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM patients WHERE patient_id = ?;", (patient_id,))
            row = cursor.fetchone()
            if row:
                return Patient(
                    id=row["id"],
                    patient_id=row["patient_id"],
                    name=row["name"],
                    dob=row["dob"],
                    gender=row["gender"],
                    phone=row["phone"],
                    email=row["email"],
                    address=row["address"],
                    emergency_contact=row["emergency_contact"],
                    blood_group=row["blood_group"],
                    created_at=row["created_at"]
                )
            return None

    def get_all(self) -> List[Patient]:
        patients = []
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM patients ORDER BY id DESC;")
            for row in cursor.fetchall():
                patients.append(Patient(
                    id=row["id"],
                    patient_id=row["patient_id"],
                    name=row["name"],
                    dob=row["dob"],
                    gender=row["gender"],
                    phone=row["phone"],
                    email=row["email"],
                    address=row["address"],
                    emergency_contact=row["emergency_contact"],
                    blood_group=row["blood_group"],
                    created_at=row["created_at"]
                ))
        return patients

    def search(self, query: str) -> List[Patient]:
        patients = []
        q = f"%{query.strip()}%"
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT * FROM patients WHERE patient_id LIKE ? OR name LIKE ? OR phone LIKE ? ORDER BY id DESC;",
                (q, q, q)
            )
            for row in cursor.fetchall():
                patients.append(Patient(
                    id=row["id"],
                    patient_id=row["patient_id"],
                    name=row["name"],
                    dob=row["dob"],
                    gender=row["gender"],
                    phone=row["phone"],
                    email=row["email"],
                    address=row["address"],
                    emergency_contact=row["emergency_contact"],
                    blood_group=row["blood_group"],
                    created_at=row["created_at"]
                ))
        return patients
