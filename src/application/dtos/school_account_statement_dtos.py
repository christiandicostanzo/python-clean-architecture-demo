from pydantic import BaseModel


class SchoolAccountStatementRequest(BaseModel):
    school_id: str


class SchoolAccountStatementResponse(BaseModel):
    school_id: str
    school_name: str
    total_invoices_amount: float
    paid_invoices_amount: float
