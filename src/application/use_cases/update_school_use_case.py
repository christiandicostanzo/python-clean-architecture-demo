from domain.interfaces.repositories.i_school_repository import ISchoolRepository
from domain.interfaces.use_cases.i_update_school_use_case import IUpdateSchoolUseCase
from application.dtos.school_dtos import UpdateSchoolRequest, SchoolResponse
from application.result.result import Result
from loguru import logger


class UpdateSchoolUseCase(IUpdateSchoolUseCase):
    def __init__(self, school_repository: ISchoolRepository):
        self.school_repository = school_repository

    def execute(
        self, school_id: str, request: UpdateSchoolRequest
    ) -> Result[SchoolResponse]:
        """
        Executes the update of an existing school's name.

        Args:
            school_id (str): The unique identifier of the school to update.
            request (UpdateSchoolRequest): DTO containing the new school name.

        Returns:
            Result[SchoolResponse]: Success result with updated school data or failure message.
        """
        try:
            if not school_id or not school_id.strip():
                return Result.fail("School ID is required.")

            if not request.name or not request.name.strip():
                return Result.fail("School name is required.")

            if len(request.name.strip()) < 3:
                return Result.fail("School name must be at least 3 characters long.")

            if len(request.name.strip()) > 200:
                return Result.fail("School name must not exceed 200 characters.")

            logger.debug("Fetching school with id {}", school_id.strip())
            school = self.school_repository.get_by_id(school_id.strip())

            if not school:
                return Result.fail("School not found.")

            school.name = request.name.strip()

            updated_school = self.school_repository.update(school)

            logger.info("School updated: {}", updated_school)
            return Result.ok(SchoolResponse.model_validate(updated_school))
        except Exception as e:
            logger.error("Error updating school: {}", e)
            return Result.fail(str(e))
