from sqlalchemy import func
from sqlalchemy.orm import Session
from domain.entities.school import School
from domain.entities.student import Student
from domain.entities.invoice import Invoice
from domain.interfaces.repositories.i_school_repository import ISchoolRepository


class SchoolRepository(ISchoolRepository):
    def __init__(self, session: Session):
        self.session = session

    def create(self, school: School) -> School:
        self.session.add(school)
        self.session.commit()
        self.session.refresh(school)
        return school

    def get_by_id(self, school_id: str) -> School | None:
        return self.session.get(School, school_id)

    def get_by_cct(self, cct: str) -> School | None:
        return self.session.query(School).filter(School.cct == cct).first()

    def get_count_students(self, school_id: str) -> int:
        return (
            self.session.query(func.count(Student.id))
            .filter(Student.school_id == school_id)
            .scalar()
        )

    def get_count_invoices(self, school_id: str) -> int:
        return (
            self.session.query(func.count(Invoice.id))
            .filter(Invoice.school_id == school_id)
            .scalar()
        )

    def delete(self, school_id: str) -> bool:
        school = self.get_by_id(school_id)
        if not school:
            return False
        self.session.delete(school)
        self.session.commit()
        return True

    def update(self, school: School) -> School:
        self.session.merge(school)
        self.session.commit()
        self.session.refresh(school)
        return school

    def get_all_paginated(self, page: int, page_size: int) -> list[School]:
        offset = (page - 1) * page_size
        return self.session.query(School).offset(offset).limit(page_size).all()

    def get_total_count(self) -> int:
        return self.session.query(func.count(School.id)).scalar()
