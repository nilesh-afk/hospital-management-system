import sqlite3

from app.config.settings import DB_PATH, ROLE_ADMIN, ROLE_DOCTOR, ROLE_RECEPTIONIST, ROLE_PHARMACIST
from app.database.schema import (
    CREATE_USERS_TABLE,
    CREATE_PATIENTS_TABLE,
    CREATE_DOCTORS_TABLE,
    CREATE_MEDICINES_TABLE,
    CREATE_PRESCRIPTIONS_TABLE,
    CREATE_APPOINTMENTS_TABLE,
    CREATE_BILLING_TABLE,
    CREATE_AUDIT_LOGS_TABLE,
    CREATE_INDEXES,
)
from app.utilities.security import hash_password
from app.utilities.logger import logger

class DatabaseManager:
    """
    Manages SQLite database connections, schema initialization, and seed data.
    """
    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self.initialize_database()

    def get_connection(self):
        """
        Returns a SQLite connection object configured for foreign keys.
        """
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.row_factory = sqlite3.Row
        return conn

    def initialize_database(self):
        """
        Executes schema initialization scripts and seeds default administrative user.
        """
        try:
            with self.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute(CREATE_USERS_TABLE)
                cursor.execute(CREATE_PATIENTS_TABLE)
                cursor.execute(CREATE_DOCTORS_TABLE)
                cursor.execute(CREATE_MEDICINES_TABLE)
                cursor.execute(CREATE_PRESCRIPTIONS_TABLE)
                cursor.execute(CREATE_APPOINTMENTS_TABLE)
                cursor.execute(CREATE_BILLING_TABLE)
                cursor.execute(CREATE_AUDIT_LOGS_TABLE)

                for index_script in CREATE_INDEXES:
                    cursor.execute(index_script)

                conn.commit()

            self._seed_default_data()
            logger.info(f"Database initialized successfully at {self.db_path}")
        except Exception as e:
            logger.error(f"Failed to initialize database: {e}")
            raise e

    def _seed_default_data(self):
        """
        Seeds default admin, doctor, receptionist, and pharmacist users if table is empty.
        """
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM users;")
            count = cursor.fetchone()[0]

            if count == 0:
                # Default Admin: admin / admin123
                admin_hash, admin_salt = hash_password("admin123")
                cursor.execute(
                    "INSERT INTO users (username, password_hash, salt, role, full_name, email) VALUES (?, ?, ?, ?, ?, ?)",
                    ("admin", admin_hash, admin_salt, ROLE_ADMIN, "System Administrator", "admin@hospital.org")
                )

                # Default Doctor: doctor / doctor123
                doc_hash, doc_salt = hash_password("doctor123")
                cursor.execute(
                    "INSERT INTO users (username, password_hash, salt, role, full_name, email) VALUES (?, ?, ?, ?, ?, ?)",
                    ("doctor", doc_hash, doc_salt, ROLE_DOCTOR, "Dr. Nilesh Pandey", "dr.nilesh@hospital.org")
                )

                # Default Receptionist: receptionist / recep123
                rec_hash, rec_salt = hash_password("recep123")
                cursor.execute(
                    "INSERT INTO users (username, password_hash, salt, role, full_name, email) VALUES (?, ?, ?, ?, ?, ?)",
                    ("receptionist", rec_hash, rec_salt, ROLE_RECEPTIONIST, "Reception Desk", "reception@hospital.org")
                )

                # Default Pharmacist: pharmacist / pharm123
                pharm_hash, pharm_salt = hash_password("pharm123")
                cursor.execute(
                    "INSERT INTO users (username, password_hash, salt, role, full_name, email) VALUES (?, ?, ?, ?, ?, ?)",
                    ("pharmacist", pharm_hash, pharm_salt, ROLE_PHARMACIST, "Main Pharmacy", "pharmacy@hospital.org")
                )

                conn.commit()
                logger.info("Default seed users created successfully.")
