from pydantic import BaseModel


class StudentAccountStatementRequest(BaseModel):
    student_id: str


class StudentAccountStatementResponse(BaseModel):
    student_id: str
    student_name: str
    pending_invoices_amount: float
    paid_invoices_amount: float
