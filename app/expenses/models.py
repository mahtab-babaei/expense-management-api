from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    CheckConstraint,
    ForeignKey
)
from app.core.database import Base
from sqlalchemy.orm import relationship


class ExpenseModel(Base):
    __tablename__ = "expenses"

    __table_args__ = (
        CheckConstraint("amount > 0", name="check_amount_positive"),
    )

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    description = Column(String(100), nullable=False)
    amount = Column(Float(), nullable=False)

    user = relationship("UserModel", back_populates="expenses")

    def __repr__(self):
        return (
            f"expense(id={self.id}, "
            f"description={self.description}, "
            f"amount={self.amount})"
        )
