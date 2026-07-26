from typing import Optional, List
from app.database.db_manager import DatabaseManager
from app.models.user import User

class UserRepository:
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager

    def find_by_username(self, username: str) -> Optional[User]:
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users WHERE username = ?;", (username,))
            row = cursor.fetchone()
            if row:
                return User(
                    id=row["id"],
                    username=row["username"],
                    password_hash=row["password_hash"],
                    salt=row["salt"],
                    role=row["role"],
                    full_name=row["full_name"],
                    email=row["email"],
                    created_at=row["created_at"]
                )
            return None

    def get_all(self) -> List[User]:
        users = []
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM users ORDER BY id DESC;")
            for row in cursor.fetchall():
                users.append(User(
                    id=row["id"],
                    username=row["username"],
                    password_hash=row["password_hash"],
                    salt=row["salt"],
                    role=row["role"],
                    full_name=row["full_name"],
                    email=row["email"],
                    created_at=row["created_at"]
                ))
        return users
