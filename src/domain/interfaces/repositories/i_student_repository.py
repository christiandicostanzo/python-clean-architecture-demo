from abc import ABC, abstractmethod
from domain.entities.student import Student


class IStudentRepository(ABC):
    @abstractmethod
    def create(self, student: Student) -> Student:
        pass

    @abstractmethod
    def get_by_id(self, student_id: str) -> Student | None:
        pass

    @abstractmethod
    def get_all(self) -> list[Student]:
        pass

    @abstractmethod
    def get_paginated(self, page: int = 1, page_size: int = 10) -> dict:
        pass

    @abstractmethod
    def get_by_school(self, school_id: str) -> list[Student]:
        pass

    @abstractmethod
    def get_by_email(self, email: str) -> Student | None:
        pass

    @abstractmethod
    def get_by_curp(self, curp: str) -> Student | None:
        pass

    @abstractmethod
    def update(self, student_id: str, **kwargs) -> Student | None:
        pass

    @abstractmethod
    def delete(self, student_id: str) -> bool:
        pass

    @abstractmethod
    def get_all_paginated(self, page: int, page_size: int) -> list[Student]:
        pass

    @abstractmethod
    def get_total_count(self) -> int:
        pass
