from domain.interfaces.repositories.i_school_repository import ISchoolRepository
from domain.interfaces.use_cases.i_create_school_use_case import ICreateSchoolUseCase
from application.dtos.school_dtos import CreateSchoolRequest, SchoolResponse
from application.result.result import Result
from domain.entities.school import School
from application.config.cache_prefixes import CachePrefixes
from infrastructure.cache.i_cache import ICache
from loguru import logger


class CreateSchoolUseCase(ICreateSchoolUseCase):
    def __init__(self, school_repository: ISchoolRepository, cache: ICache):
        self.school_repository = school_repository
        self.cache = cache

    def execute(self, request: CreateSchoolRequest) -> Result[SchoolResponse]:
        """
        Executes the creation of a new school.

        Args:
            request (CreateSchoolRequest): DTO containing school name and optional CCT.

        Returns:
            Result[SchoolResponse]: Success result with created school data or failure message.
        """
        try:
            logger.info("Creating school: {}", request)
            if not request.name or not request.name.strip():
                return Result.fail("School name is required.")

            if len(request.name.strip()) < 3:
                return Result.fail("School name must be at least 3 characters long.")

            if len(request.name.strip()) > 200:
                return Result.fail("School name must not exceed 200 characters.")

            if request.cct and len(request.cct.strip()) > 10:
                return Result.fail("CCT must not exceed 10 characters.")

            if request.cct:
                logger.debug(
                    "Checking if school with CCT {} already exists", request.cct.strip()
                )
                if self.school_repository.get_by_cct(request.cct.strip()):
                    return Result.fail("A school with this CCT already exists.")

            new_school = School(
                name=request.name.strip(),
                cct=request.cct.strip() if request.cct else None,
            )

            school = self.school_repository.create(new_school)

            # Invalidate school list cache
            self.cache.delete_by_pattern(f"{CachePrefixes.SCHOOL_LIST}:*")
            logger.debug("Invalidated school list cache")

            logger.info("School created: {}", school)
            return Result.ok(SchoolResponse.model_validate(school))
        except Exception as e:
            logger.error("Error creating school: {}", e)
            return Result.fail(str(e))
