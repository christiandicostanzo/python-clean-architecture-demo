from pydantic import BaseModel
from typing import Optional


class CreateSchoolRequest(BaseModel):
    name: str
    cct: Optional[str] = None


class SchoolResponse(BaseModel):
    id: str
    name: str
    cct: Optional[str] = None

    class Config:
        from_attributes = True


class DeleteSchoolResponse(BaseModel):
    id: str
    message: str


class UpdateSchoolRequest(BaseModel):
    name: str


class GetSchoolsListRequest(BaseModel):
    page: int = 1
    page_size: int = 10
