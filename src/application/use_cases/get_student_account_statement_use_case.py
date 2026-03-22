from domain.interfaces.repositories.i_student_repository import IStudentRepository
from domain.interfaces.repositories.i_invoice_repository import IInvoiceRepository
from domain.interfaces.use_cases.i_get_student_account_statement_use_case import (
    IGetStudentAccountStatementUseCase,
)
from application.dtos.student_account_statement_dtos import (
    StudentAccountStatementRequest,
    StudentAccountStatementResponse,
)
from application.result.result import Result
from infrastructure.cache.i_cache import ICache
from application.config.cache_prefixes import CachePrefixes
from loguru import logger

CACHE_TTL = 120  # Cache duration in minutes


class GetStudentAccountStatementUseCase(IGetStudentAccountStatementUseCase):
    def __init__(
        self,
        student_repository: IStudentRepository,
        invoice_repository: IInvoiceRepository,
        cache: ICache,
    ):
        self.student_repository = student_repository
        self.invoice_repository = invoice_repository
        self.cache = cache

    def execute(
        self, request: StudentAccountStatementRequest
    ) -> Result[StudentAccountStatementResponse]:
        """
        Fetches the account statement for a specific student, including paid and pending amounts.

        Args:
            request (StudentAccountStatementRequest): DTO containing the student ID.

        Returns:
            Result[StudentAccountStatementResponse]: Success result with account statement data or failure message.
        """
        try:
            logger.info(
                "Fetching account statement for student with id {}", request.student_id
            )

            if not request.student_id or not request.student_id.strip():
                return Result.fail("Student ID is required.")

            student_id = request.student_id.strip()
            cache_key = f"{CachePrefixes.STUDENT_ACCOUNT_STATEMENT}:{student_id}"

            cached = self.cache.get(cache_key)
            if cached:
                logger.debug("Cache hit for key {}", cache_key)
                return Result.ok(StudentAccountStatementResponse(**cached))

            logger.debug("Cache miss for key {}", cache_key)
            student = self.student_repository.get_by_id(student_id)
            if not student:
                logger.debug("Student not found.")
                return Result.fail("Student not found.")

            paid_amount = self.invoice_repository.get_paid_amount_by_student(student.id)
            pending_amount = self.invoice_repository.get_pending_amount_by_student(
                student.id
            )

            response = StudentAccountStatementResponse(
                student_id=student.id,
                student_name=student.full_name,
                pending_invoices_amount=pending_amount,
                paid_invoices_amount=paid_amount,
            )

            self.cache.put(cache_key, response.model_dump(), CACHE_TTL)
            logger.debug("Cached result for key {}", cache_key)

            return Result.ok(response)
        except Exception as e:
            logger.error("Error getting student account statement: {}", e)
            return Result.fail(str(e))
