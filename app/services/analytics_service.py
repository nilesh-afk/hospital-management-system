from app.database.db_manager import DatabaseManager

class AnalyticsService:
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def get_dashboard_metrics(self) -> dict:
        """
        Calculates real-time clinical and operational analytics metrics.
        """
        metrics = {
            "total_patients": 0,
            "total_prescriptions": 0,
            "gender_distribution": {},
            "blood_group_distribution": {},
            "recent_registrations": 0
        }

        with self.db.get_connection() as conn:
            cursor = conn.cursor()

            # Total Patients
            cursor.execute("SELECT COUNT(*) FROM patients;")
            metrics["total_patients"] = cursor.fetchone()[0]

            # Total Prescriptions
            cursor.execute("SELECT COUNT(*) FROM prescriptions;")
            metrics["total_prescriptions"] = cursor.fetchone()[0]

            # Gender Distribution
            cursor.execute("SELECT gender, COUNT(*) FROM patients GROUP BY gender;")
            for row in cursor.fetchall():
                metrics["gender_distribution"][row[0] or "Unknown"] = row[1]

            # Blood Group Distribution
            cursor.execute("SELECT blood_group, COUNT(*) FROM patients GROUP BY blood_group;")
            for row in cursor.fetchall():
                metrics["blood_group_distribution"][row[0] or "N/A"] = row[1]

        return metrics
