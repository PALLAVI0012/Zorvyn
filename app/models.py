from sqlalchemy import Column, Integer, String, Float, DateTime, Enum
from datetime import datetime
from enum import Enum as PyEnum
from .database import Base

class TransactionType(PyEnum):
    income = "income"
    expense = "expense"

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float, nullable=False)
    type = Column(Enum(TransactionType), nullable=False)
    category = Column(String, nullable=False)
    date = Column(DateTime, nullable=False, default=datetime.utcnow)
    notes = Column(String, nullable=True)
    user_id = Column(Integer, nullable=False)