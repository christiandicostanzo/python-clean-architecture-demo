from abc import ABC, abstractmethod
from application.result.result import Result


class IGetInvoiceByIdUseCase(ABC):
    @abstractmethod
    def execute(self, invoice_id: str) -> Result:
        pass
