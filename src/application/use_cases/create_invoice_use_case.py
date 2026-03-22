from domain.interfaces.repositories.i_invoice_repository import IInvoiceRepository
from domain.interfaces.repositories.i_student_repository import IStudentRepository
from domain.interfaces.use_cases.i_create_invoice_use_case import ICreateInvoiceUseCase
from application.dtos.invoice_dtos import CreateInvoiceRequest, CreateInvoiceResponse
from application.result.result import Result
from application.config.cache_prefixes import CachePrefixes
from infrastructure.cache.i_cache import ICache
from domain.entities.invoice import Invoice, InvoiceStatus
from loguru import logger


class CreateInvoiceUseCase(ICreateInvoiceUseCase):
    def __init__(
        self,
        invoice_repository: IInvoiceRepository,
        student_repository: IStudentRepository,
        cache: ICache,
    ):
        self.invoice_repository = invoice_repository
        self.student_repository = student_repository
        self.cache = cache

    def execute(self, request: CreateInvoiceRequest) -> Result[CreateInvoiceResponse]:
        """
        Executes the creation of a new invoice.

        Args:
            request (CreateInvoiceRequest): DTO containing invoice description, amount, and student ID.

        Returns:
            Result[CreateInvoiceResponse]: Success result with created invoice data or failure message.
        """
        try:
            logger.info("Creating invoice: {}", request)

            if not request.description or not request.description.strip():
                return Result.fail("Description is required.")

            if len(request.description.strip()) < 3:
                return Result.fail("Description must be at least 3 characters long.")

            if len(request.description.strip()) > 300:
                return Result.fail("Description must not exceed 300 characters.")

            if request.amount is None:
                return Result.fail("Amount is required.")

            if request.amount <= 0:
                return Result.fail("Amount must be greater than zero.")

            if not request.student_id or not request.student_id.strip():
                return Result.fail("Student ID is required.")

            logger.debug("Fetching student with id {}", request.student_id.strip())
            student = self.student_repository.get_by_id(request.student_id.strip())
            if not student:
                return Result.fail("Student not found.")

            new_invoice = Invoice(
                description=request.description.strip(),
                amount=request.amount,
                status=InvoiceStatus.PENDING,
                student_id=request.student_id.strip(),
                school_id=student.school_id,
            )

            invoice = self.invoice_repository.create(new_invoice)

            # Invalidate cache for school and student account statements
            school_cache_key = (
                f"{CachePrefixes.SCHOOL_ACCOUNT_STATEMENT}:{invoice.school_id}"
            )
            student_cache_key = (
                f"{CachePrefixes.STUDENT_ACCOUNT_STATEMENT}:{invoice.student_id}"
            )
            self.cache.delete(school_cache_key)
            self.cache.delete(student_cache_key)

            logger.info("Invoice created: {}", invoice)
            return Result.ok(CreateInvoiceResponse.model_validate(invoice))
        except Exception as e:
            logger.error("Error creating invoice: {}", e)
            return Result.fail(str(e))
