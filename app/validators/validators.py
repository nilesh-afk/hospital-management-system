import re
from datetime import datetime

class ValidationError(Exception):
    """Custom exception raised when data validation fails."""
    pass

def validate_email(email: str) -> bool:
    if not email:
        return True # Optional field
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return bool(re.match(pattern, email.strip()))

def validate_phone(phone: str) -> bool:
    if not phone:
        return False
    # Allow numbers, spaces, plus, dashes, length 7 to 15
    cleaned = re.sub(r'[\s\-\+]', '', phone)
    return cleaned.isdigit() and 7 <= len(cleaned) <= 15

def validate_date(date_str: str) -> bool:
    if not date_str:
        return False
    for fmt in ('%Y-%m-%d', '%d/%m/%Y', '%d-%m-%Y'):
        try:
            datetime.strptime(date_str.strip(), fmt)
            return True
        except ValueError:
            pass
    return False

def validate_patient_data(data: dict):
    """
    Validates patient form input data dictionary.
    Raises ValidationError if required fields are missing or invalid.
    """
    required = ["name", "patient_id", "phone", "dob", "gender"]
    for req in required:
        val = data.get(req)
        if not val or str(val).strip() == "":
            raise ValidationError(f"Field '{req.replace('_', ' ').title()}' is required.")

    if not validate_phone(data.get("phone")):
        raise ValidationError("Invalid Phone Number format.")

    if data.get("email") and not validate_email(data.get("email")):
        raise ValidationError("Invalid Email Address format.")

    if not validate_date(data.get("dob")):
        raise ValidationError("Invalid Date of Birth format (Use YYYY-MM-DD).")
