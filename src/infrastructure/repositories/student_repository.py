from sqlalchemy.orm import Session, joinedload
from domain.entities.student import Student
from domain.interfaces.repositories.i_student_repository import IStudentRepository


class StudentRepository(IStudentRepository):
    def __init__(self, session: Session):
        self.session = session

    def create(self, student: Student) -> Student:
        self.session.add(student)
        self.session.commit()
        self.session.refresh(student)
        return student

    def get_by_id(self, student_id: str) -> Student | None:
        return (
            self.session.query(Student)
            .options(joinedload(Student.school))
            .filter(Student.id == student_id)
            .first()
        )

    def get_all(self) -> list[Student]:
        return self.session.query(Student).all()

    def get_paginated(self, page: int = 1, page_size: int = 10) -> dict:
        total = self.session.query(Student).count()
        total_pages = (total + page_size - 1) // page_size
        offset = (page - 1) * page_size
        items = self.session.query(Student).offset(offset).limit(page_size).all()
        return {
            "items": items,
            "page": page,
            "page_size": page_size,
            "total": total,
            "total_pages": total_pages,
        }

    def get_by_school(self, school_id: str) -> list[Student]:
        return self.session.query(Student).filter(Student.school_id == school_id).all()

    def get_by_email(self, email: str) -> Student | None:
        return self.session.query(Student).filter(Student.email == email).first()

    def get_by_curp(self, curp: str) -> Student | None:
        return self.session.query(Student).filter(Student.curp == curp).first()

    def update(self, student_id: str, **kwargs) -> Student | None:
        student = self.get_by_id(student_id)
        if not student:
            return None
        for key, value in kwargs.items():
            if hasattr(student, key):
                setattr(student, key, value)
        self.session.commit()
        self.session.refresh(student)
        return student

    def delete(self, student_id: str) -> bool:
        student = self.get_by_id(student_id)
        if not student:
            return False
        self.session.delete(student)
        self.session.commit()
        return True

    def get_all_paginated(self, page: int, page_size: int) -> list[Student]:
        offset = (page - 1) * page_size
        return self.session.query(Student).offset(offset).limit(page_size).all()

    def get_total_count(self) -> int:
        return self.session.query(Student).count()
