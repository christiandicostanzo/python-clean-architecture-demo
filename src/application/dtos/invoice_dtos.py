from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from application.dtos.school_dtos import SchoolResponse


class CreateInvoiceRequest(BaseModel):
    description: str
    amount: float
    student_id: str


class CreateInvoiceResponse(BaseModel):
    id: str
    description: str
    amount: float
    issued_at: datetime
    status: str
    student_id: str
    school_id: str

    class Config:
        from_attributes = True


class InvoiceStudentResponse(BaseModel):
    id: str
    full_name: str
    curp: str
    email: str
    school_id: str

    class Config:
        from_attributes = True


class GetInvoiceByIdResponse(BaseModel):
    id: str
    description: str
    amount: float
    issued_at: datetime
    status: str
    student_id: str
    school_id: str
    student: Optional[InvoiceStudentResponse] = None
    school: Optional[SchoolResponse] = None

    class Config:
        from_attributes = True

