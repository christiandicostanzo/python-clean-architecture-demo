from abc import ABC, abstractmethod
from domain.entities.school import School


class ISchoolRepository(ABC):
    @abstractmethod
    def create(self, school: School) -> School:
        pass

    @abstractmethod
    def get_by_id(self, school_id: str) -> School | None:
        pass

    @abstractmethod
    def get_by_cct(self, cct: str) -> School | None:
        pass

    @abstractmethod
    def get_count_students(self, school_id: str) -> int:
        pass

    @abstractmethod
    def get_count_invoices(self, school_id: str) -> int:
        pass

    @abstractmethod
    def delete(self, school_id: str) -> bool:
        pass

    @abstractmethod
    def update(self, school: School) -> School:
        pass

    @abstractmethod
    def get_all_paginated(self, page: int, page_size: int) -> list[School]:
        pass

    @abstractmethod
    def get_total_count(self) -> int:
        pass
