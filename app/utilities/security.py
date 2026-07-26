import hashlib
import os
import re

def hash_password(password: str, salt: bytes = None) -> tuple[str, str]:
    """
    Hashes a password using PBKDF2 with SHA256 and a random salt.
    Returns (hex_hash, hex_salt).
    """
    if salt is None:
        salt = os.urandom(16)
    key = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        iterations=100000
    )
    return key.hex(), salt.hex()

def verify_password(stored_password_hash: str, stored_salt_hex: str, provided_password: str) -> bool:
    """
    Verifies a provided password against stored hash and salt.
    """
    salt = bytes.fromhex(stored_salt_hex)
    key = hashlib.pbkdf2_hmac(
        'sha256',
        provided_password.encode('utf-8'),
        salt,
        iterations=100000
    )
    return key.hex() == stored_password_hash

def sanitize_input(text: str) -> str:
    """
    Sanitizes string input against HTML/script injections and removes leading/trailing spaces.
    """
    if not isinstance(text, str):
        return ""
    # Strip dangerous HTML tags
    cleaned = re.sub(r'<[^>]*>', '', text)
    return cleaned.strip()
