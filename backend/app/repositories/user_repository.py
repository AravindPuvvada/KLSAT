
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.user import User


class UserRepository:

    def __init__(self, db: Session):
        self.db = db

    # Find a user using email
    def get_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        return self.db.scalar(statement)

    # Find a user using ID
    def get_by_id(self, user_id: int) -> User | None:
        statement = select(User).where(User.user_id == user_id)
        return self.db.scalar(statement)

    # Add a new user to the database session
    def add(self, user: User) -> User:
        self.db.add(user)
        self.db.flush()
        return user
