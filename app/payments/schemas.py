from pydantic import BaseModel
from typing import Optional
from enum import Enum
from datetime import datetime

class PaymentStatus(str, Enum):
    pending = "pending"
    completed = "completed"
    failed = "failed"

class PaymentCreate(BaseModel):
    receiver_id: int
    amount: float
    description: Optional[str] = None
    group_id: Optional[int] = None  # ✅ Optional group link


class PaymentOut(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    amount: float
    description: Optional[str]
    status: PaymentStatus
    created_at: datetime

    class Config:
        orm_mode = True
