from pydantic import BaseModel, ConfigDict
from typing import Optional
from datetime import datetime

class EnrollmentBase(BaseModel):
    course_id: int

class EnrollmentCreate(EnrollmentBase):
    whatsapp_group_link: Optional[str] = None

class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    status: str
    whatsapp_group_link: Optional[str] = None
    enrolled_at: datetime
    completed_at: Optional[datetime] = None
    model_config = ConfigDict(from_attributes=True)

class PaymentBase(BaseModel):
    enrollment_id: int
    amount: int

class PaymentCreate(PaymentBase):
    payment_method: Optional[str] = None

class PaymentUpdate(BaseModel):
    status: str
    transaction_id: Optional[str] = None
    payment_method: Optional[str] = None

class PaymentResponse(BaseModel):
    id: int
    enrollment_id: int
    amount: int
    status: str
    transaction_id: Optional[str] = None
    payment_method: Optional[str] = None
    model_config = ConfigDict(from_attributes=True)