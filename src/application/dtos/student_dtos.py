from pydantic import BaseModel
from typing import Optional
from application.dtos.school_dtos import SchoolResponse


class CreateStudentRequest(BaseModel):
    full_name: str
    curp: str
    email: str
    school_id: str


class StudentResponse(BaseModel):
    id: str
    full_name: str
    curp: str
    email: str
    school_id: str

    class Config:
        from_attributes = True


class GetStudentByIdResponse(BaseModel):
    id: str
    full_name: str
    curp: str
    email: str
    school_id: str
    school: Optional[SchoolResponse] = None

    class Config:
        from_attributes = True


class GetStudentsListRequest(BaseModel):
    page: int = 1
    page_size: int = 10
