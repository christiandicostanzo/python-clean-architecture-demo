from domain.interfaces.repositories.i_school_repository import ISchoolRepository
from domain.interfaces.repositories.i_invoice_repository import IInvoiceRepository
from domain.interfaces.use_cases.i_get_account_statement_use_case import (
    IGetSchoolAccountStatementUseCase,
)
from application.dtos.school_account_statement_dtos import (
    SchoolAccountStatementRequest,
    SchoolAccountStatementResponse,
)
from application.result.result import Result
from infrastructure.cache.i_cache import ICache
from application.config.cache_prefixes import CachePrefixes
from loguru import logger

CACHE_TTL = 120  # Cache duration in minutes


class GetSchoolAccountStatementUseCase(IGetSchoolAccountStatementUseCase):
    def __init__(
        self,
        school_repository: ISchoolRepository,
        invoice_repository: IInvoiceRepository,
        cache: ICache,
    ):
        self.school_repository = school_repository
        self.invoice_repository = invoice_repository
        self.cache = cache

    def execute(
        self, request: SchoolAccountStatementRequest
    ) -> Result[SchoolAccountStatementResponse]:
        """
        Fetches the account statement for a specific school, including total, paid, and pending amounts.

        Args:
            request (SchoolAccountStatementRequest): DTO containing the school ID.

        Returns:
            Result[SchoolAccountStatementResponse]: Success result with account statement data or failure message.
        """
        try:
            logger.info(
                "Fetching account statement for school with id {}", request.school_id
            )

            if not request.school_id or not request.school_id.strip():
                return Result.fail("School ID is required.")

            school_id = request.school_id.strip()
            cache_key = f"{CachePrefixes.SCHOOL_ACCOUNT_STATEMENT}:{school_id}"

            cached = self.cache.get(cache_key)
            if cached:
                logger.debug("Cache hit for key {}", cache_key)
                return Result.ok(SchoolAccountStatementResponse(**cached))

            logger.debug("Cache miss for key {}", cache_key)
            school = self.school_repository.get_by_id(school_id)
            if not school:
                logger.debug("School not found.")
                return Result.fail("School not found.")

            total_amount = self.invoice_repository.get_total_amount_by_school(school.id)
            paid_amount = self.invoice_repository.get_paid_amount_by_school(school.id)
            pending_amount = self.invoice_repository.get_pending_amount_by_school(
                school.id
            )

            response = SchoolAccountStatementResponse(
                school_id=school.id,
                school_name=school.name,
                total_invoices_amount=total_amount,
                paid_invoices_amount=paid_amount,
                pending_invoices_amount=pending_amount,
            )

            self.cache.put(cache_key, response.model_dump(), CACHE_TTL)
            logger.debug("Cached result for key {}", cache_key)

            return Result.ok(response)
        except Exception as e:
            logger.error("Error getting school account statement: {}", e)
            return Result.fail(str(e))
