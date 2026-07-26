import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"
LOGS_DIR = BASE_DIR / "logs"
EXPORTS_DIR = BASE_DIR / "exports"

# Create directories if they don't exist
for directory in [DATA_DIR, LOGS_DIR, EXPORTS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Database Settings
DB_PATH = DATA_DIR / "hospital_enterprise.db"

# App Branding
APP_NAME = "Apex Care — Enterprise Hospital Management System"
APP_VERSION = "2.0.0"

# Role Configurations
ROLE_ADMIN = "Admin"
ROLE_DOCTOR = "Doctor"
ROLE_RECEPTIONIST = "Receptionist"
ROLE_PHARMACIST = "Pharmacist"

ROLES = [ROLE_ADMIN, ROLE_DOCTOR, ROLE_RECEPTIONIST, ROLE_PHARMACIST]
