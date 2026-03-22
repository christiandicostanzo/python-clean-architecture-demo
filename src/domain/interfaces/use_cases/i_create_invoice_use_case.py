from abc import ABC, abstractmethod
from application.dtos.invoice_dtos import CreateInvoiceRequest
from application.result.result import Result


class ICreateInvoiceUseCase(ABC):
    @abstractmethod
    def execute(self, request: CreateInvoiceRequest) -> Result:
        pass
