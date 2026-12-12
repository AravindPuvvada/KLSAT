
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.user import User
from app.repositories.user_repository import UserRepository
from app.core.security import hash_password, verify_password


class EmailAlreadyRegisteredError(Exception):
    pass


class UserService:

    def __init__(self, db: Session):
        self.db = db
        self.user_repository = UserRepository(db)

    # Authenticate user using email and password
    def authenticate_user(
        self,
        email: str,
        password: str
    ) -> User | None:

        user = self.user_repository.get_by_email(email)

        if not user:
            return None

        if not verify_password(password, user.password_hash):
            return None

        return user

    # Register a new user
    def register_user(
        self,
        email: str,
        password: str,
        phone_number: str | None = None,
        gender: str | None = None
    ) -> User:

        existing_user = self.user_repository.get_by_email(email)

        if existing_user:
            raise EmailAlreadyRegisteredError("Email already registered")

        user = User(
            email=email,
            password_hash=hash_password(password),
            phone_number=phone_number,
            gender=gender
        )

        try:
            self.user_repository.add(user)
            self.db.commit()
            self.db.refresh(user)
            return user

        except IntegrityError as exc:
            self.db.rollback()
            raise EmailAlreadyRegisteredError(
                "Email already registered"
            ) from exc

        except Exception:
            self.db.rollback()
            raise
