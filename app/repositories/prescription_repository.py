from typing import List, Optional
from app.database.db_manager import DatabaseManager
from app.models.prescription import Prescription

class PrescriptionRepository:
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def add(self, p: Prescription) -> int:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO prescriptions (
                    patient_id, doctor_name, tablet_name, reference_no, dose,
                    no_of_tablets, lot_no, issue_date, exp_date, daily_dose,
                    side_effects, blood_pressure, storage_advice, notes
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
                """,
                (p.patient_id, p.doctor_name, p.tablet_name, p.reference_no, p.dose,
                 p.no_of_tablets, p.lot_no, p.issue_date, p.exp_date, p.daily_dose,
                 p.side_effects, p.blood_pressure, p.storage_advice, p.notes)
            )
            conn.commit()
            return cursor.lastrowid

    def delete(self, prescription_id: int) -> bool:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM prescriptions WHERE id = ?;", (prescription_id,))
            conn.commit()
            return cursor.rowcount > 0

    def get_by_patient(self, patient_id: str) -> List[Prescription]:
        prescriptions = []
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM prescriptions WHERE patient_id = ? ORDER BY id DESC;", (patient_id,))
            for row in cursor.fetchall():
                prescriptions.append(Prescription(
                    id=row["id"],
                    patient_id=row["patient_id"],
                    doctor_name=row["doctor_name"],
                    tablet_name=row["tablet_name"],
                    reference_no=row["reference_no"],
                    dose=row["dose"],
                    no_of_tablets=row["no_of_tablets"],
                    lot_no=row["lot_no"],
                    issue_date=row["issue_date"],
                    exp_date=row["exp_date"],
                    daily_dose=row["daily_dose"],
                    side_effects=row["side_effects"],
                    blood_pressure=row["blood_pressure"],
                    storage_advice=row["storage_advice"],
                    notes=row["notes"],
                    created_at=row["created_at"]
                ))
        return prescriptions

    def get_all(self) -> List[Prescription]:
        prescriptions = []
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM prescriptions ORDER BY id DESC;")
            for row in cursor.fetchall():
                prescriptions.append(Prescription(
                    id=row["id"],
                    patient_id=row["patient_id"],
                    doctor_name=row["doctor_name"],
                    tablet_name=row["tablet_name"],
                    reference_no=row["reference_no"],
                    dose=row["dose"],
                    no_of_tablets=row["no_of_tablets"],
                    lot_no=row["lot_no"],
                    issue_date=row["issue_date"],
                    exp_date=row["exp_date"],
                    daily_dose=row["daily_dose"],
                    side_effects=row["side_effects"],
                    blood_pressure=row["blood_pressure"],
                    storage_advice=row["storage_advice"],
                    notes=row["notes"],
                    created_at=row["created_at"]
                ))
        return prescriptions
