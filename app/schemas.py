from datetime import datetime
from typing import Optional
from pydantic import BaseModel

class ExpenseCreate(BaseModel):
    title: str
    amount: float
    category: str = "General"

class ExpenseUpdate(BaseModel):
    title: Optional[str] = None
    amount: Optional[float] = None
    category: Optional[str] = None

class ExpenseOut(BaseModel):
    id: int
    title: str
    amount: float
    category: str
    created_at: datetime

    class Config:
        from_attributes = True