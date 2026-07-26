from typing import Optional
from app.repositories.user_repository import UserRepository
from app.models.user import User
from app.utilities.security import verify_password
from app.utilities.logger import log_audit

class AuthService:
    """
    Handles User Authentication, Session State, and Role-Based Authorization.
    """
    _current_user: Optional[User] = None

    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def login(self, username: str, password: str) -> Optional[User]:
        user = self.user_repo.find_by_username(username.strip())
        if not user:
            log_audit(username, "LOGIN_FAILED", "User not found")
            return None

        if verify_password(user.password_hash, user.salt, password):
            AuthService._current_user = user
            log_audit(username, "LOGIN_SUCCESS", f"Role: {user.role}")
            return user
        else:
            log_audit(username, "LOGIN_FAILED", "Invalid password")
            return None

    def logout(self):
        if AuthService._current_user:
            log_audit(AuthService._current_user.username, "LOGOUT", "User logged out")
            AuthService._current_user = None

    @classmethod
    def get_current_user(cls) -> Optional[User]:
        return cls._current_user

    @classmethod
    def is_authenticated(cls) -> bool:
        return cls._current_user is not None

    @classmethod
    def has_role(cls, *roles: str) -> bool:
        if not cls._current_user:
            return False
        return cls._current_user.role in roles
