from app.core.database import Base
from sqlalchemy import Column, Integer, String, Boolean, DateTime, func
from sqlalchemy.orm import relationship
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


class UserModel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(250), nullable=False, unique=True)
    hashed_password = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(),
                        server_onupdate=func.now())

    expenses = relationship("ExpenseModel", back_populates="user")

    def set_password(self, plain_text: str) -> None:
        self.hashed_password = self.hash_password(plain_text)

    def hash_password(self, plain_password: str) -> str:
        """Hashed the given password using bcrypt"""
        return pwd_context.hash(plain_password)

    def verify_password(self, plain_password: str) -> bool:
        """Verifies the given password against the stored hash"""
        return pwd_context.verify(plain_password, self.hashed_password)
