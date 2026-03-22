from domain.interfaces.repositories.i_school_repository import ISchoolRepository
from domain.interfaces.use_cases.i_get_school_by_id_use_case import (
    IGetSchoolByIdUseCase,
)
from application.dtos.school_dtos import SchoolResponse
from application.result.result import Result


class GetSchoolByIdUseCase(IGetSchoolByIdUseCase):
    def __init__(self, school_repository: ISchoolRepository):
        self.school_repository = school_repository

    def execute(self, school_id: str) -> Result[SchoolResponse]:
        """
        Fetches a school by its unique identifier.

        Args:
            school_id (str): The unique identifier of the school.

        Returns:
            Result[SchoolResponse]: Success result with school data or failure message.
        """
        if not school_id or not school_id.strip():
            return Result.fail("School ID is required.")

        school = self.school_repository.get_by_id(school_id.strip())

        if not school:
            return Result.fail("School not found.")

        return Result.ok(SchoolResponse.model_validate(school))
