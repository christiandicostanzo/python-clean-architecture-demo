from abc import ABC, abstractmethod
from domain.entities.invoice import Invoice


class IInvoiceRepository(ABC):
    @abstractmethod
    def create(self, invoice: Invoice) -> Invoice:
        pass

    @abstractmethod
    def get_by_id(self, invoice_id: str) -> Invoice | None:
        pass

    @abstractmethod
    def get_total_amount_by_school(self, school_id: str) -> float:
        pass

    @abstractmethod
    def get_paid_amount_by_school(self, school_id: str) -> float:
        pass

    @abstractmethod
    def get_pending_amount_by_school(self, school_id: str) -> float:
        pass

    @abstractmethod
    def get_paid_amount_by_student(self, student_id: str) -> float:
        pass

    @abstractmethod
    def get_pending_amount_by_student(self, student_id: str) -> float:
        pass
