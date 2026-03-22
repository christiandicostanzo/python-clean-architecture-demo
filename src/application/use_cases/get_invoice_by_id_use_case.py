from domain.interfaces.repositories.i_invoice_repository import IInvoiceRepository
from domain.interfaces.use_cases.i_get_invoice_by_id_use_case import (
    IGetInvoiceByIdUseCase,
)
from application.dtos.invoice_dtos import GetInvoiceByIdResponse
from application.result.result import Result
from loguru import logger


class GetInvoiceByIdUseCase(IGetInvoiceByIdUseCase):
    def __init__(self, invoice_repository: IInvoiceRepository):
        self.invoice_repository = invoice_repository

    def execute(self, invoice_id: str) -> Result[GetInvoiceByIdResponse]:
        """
        Fetches an invoice by its unique identifier.

        Args:
            invoice_id (str): The unique identifier of the invoice.

        Returns:
            Result[GetInvoiceByIdResponse]: Success result with invoice data or failure message.
        """
        try:
            if not invoice_id or not invoice_id.strip():
                return Result.fail("Invoice ID is required.")

            logger.debug("Fetching invoice with id {}", invoice_id.strip())
            invoice = self.invoice_repository.get_by_id(invoice_id.strip())

            if not invoice:
                return Result.fail("Invoice not found.")

            return Result.ok(GetInvoiceByIdResponse.model_validate(invoice))
        except Exception as e:
            logger.error("Error fetching invoice: {}", e)
            return Result.fail(str(e))
