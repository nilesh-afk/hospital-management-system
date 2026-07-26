import logging
import sys
from app.config.settings import LOGS_DIR

# Set up main logger
logger = logging.getLogger("HMS_Enterprise")
logger.setLevel(logging.INFO)

# File Handler
file_handler = logging.FileHandler(LOGS_DIR / "hms_audit.log")
file_handler.setLevel(logging.INFO)

# Console Handler
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.WARNING)

# Formatter
formatter = logging.Formatter(
    '[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

def log_audit(username: str, action: str, details: str):
    """
    Logs security and user audit events.
    """
    logger.info(f"AUDIT | User: {username} | Action: {action} | Details: {details}")
