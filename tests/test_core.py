"""
Apex Care HMS — Unit Tests for Security, Validators, and Patient Service.
"""
import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.utilities.security import hash_password, verify_password, sanitize_input
from app.validators.validators import validate_email, validate_phone, validate_date, validate_patient_data, ValidationError


# ─── Security Tests ──────────────────────────────────────────────────────────

class TestSecurity:
    def test_password_hash_returns_hex_strings(self):
        pwd_hash, salt = hash_password("test123")
        assert isinstance(pwd_hash, str)
        assert isinstance(salt, str)
        assert len(pwd_hash) == 64  # SHA256 hex = 64 chars

    def test_password_verify_correct(self):
        pwd_hash, salt = hash_password("securePass@99")
        assert verify_password(pwd_hash, salt, "securePass@99") is True

    def test_password_verify_wrong(self):
        pwd_hash, salt = hash_password("rightPassword")
        assert verify_password(pwd_hash, salt, "wrongPassword") is False

    def test_unique_salts_per_hash(self):
        _, salt1 = hash_password("samepassword")
        _, salt2 = hash_password("samepassword")
        assert salt1 != salt2

    def test_sanitize_strips_html_tags(self):
        result = sanitize_input("<script>alert('xss')</script>hello")
        assert "<script>" not in result
        assert "hello" in result

    def test_sanitize_strips_whitespace(self):
        assert sanitize_input("  hello world  ") == "hello world"

    def test_sanitize_non_string_returns_empty(self):
        assert sanitize_input(None) == ""
        assert sanitize_input(123) == ""


# ─── Validator Tests ─────────────────────────────────────────────────────────

class TestValidators:
    def test_valid_email(self):
        assert validate_email("nilesh@example.com") is True

    def test_invalid_email(self):
        assert validate_email("notanemail") is False

    def test_empty_email_is_valid(self):
        assert validate_email("") is True  # Optional field

    def test_valid_phone(self):
        assert validate_phone("9876543210") is True
        assert validate_phone("+91 98765 43210") is True

    def test_invalid_phone_too_short(self):
        assert validate_phone("123") is False

    def test_invalid_phone_letters(self):
        assert validate_phone("ABCDEFGHIJ") is False

    def test_valid_date_formats(self):
        assert validate_date("2000-01-15") is True
        assert validate_date("15/01/2000") is True
        assert validate_date("15-01-2000") is True

    def test_invalid_date(self):
        assert validate_date("not-a-date") is False
        assert validate_date("") is False

    def test_validate_patient_data_raises_on_missing_required(self):
        with pytest.raises(ValidationError):
            validate_patient_data({"name": "", "patient_id": "P001", "phone": "9999999999", "dob": "2000-01-01", "gender": "M"})

    def test_validate_patient_data_raises_on_invalid_phone(self):
        with pytest.raises(ValidationError):
            validate_patient_data({"name": "Test", "patient_id": "P001", "phone": "abc", "dob": "2000-01-01", "gender": "M"})

    def test_validate_patient_data_passes_with_valid_data(self):
        # Should not raise
        validate_patient_data({
            "name": "Nilesh Pandey",
            "patient_id": "P001",
            "phone": "9876543210",
            "dob": "1998-05-15",
            "gender": "Male"
        })
