from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from enum import Enum
from typing import Optional

class TransactionType(str, Enum):
    income = "income"
    expense = "expense"

class TransactionBase(BaseModel):
    amount: float = Field(..., gt=0, le=10000000.0)
    type: TransactionType
    category: str = Field(..., min_length=1)
    date: datetime
    notes: Optional[str] = None
    user_id: int

    @field_validator('category')
    @classmethod
    def validate_category(cls, v):
        if not v or not v.strip():
            raise ValueError('Category must not be empty or whitespace')
        return v.strip()

class TransactionCreate(TransactionBase):
    pass

class TransactionUpdate(BaseModel):
    amount: Optional[float] = Field(None, gt=0, le=10000000.0)
    type: Optional[TransactionType] = None
    category: Optional[str] = None
    date: Optional[datetime] = None
    notes: Optional[str] = None
    user_id: Optional[int] = None

    @field_validator('category')
    @classmethod
    def validate_category(cls, v):
        if v is not None and (not v or not v.strip()):
            raise ValueError('Category must not be empty or whitespace')
        return v.strip() if v else v

class TransactionResponse(TransactionBase):
    id: int

    model_config = {"from_attributes": True}