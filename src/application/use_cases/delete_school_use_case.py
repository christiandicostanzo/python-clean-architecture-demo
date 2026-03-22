from domain.interfaces.repositories.i_school_repository import ISchoolRepository
from domain.interfaces.use_cases.i_delete_school_use_case import IDeleteSchoolUseCase
from application.dtos.school_dtos import DeleteSchoolResponse
from application.result.result import Result
from loguru import logger


class DeleteSchoolUseCase(IDeleteSchoolUseCase):
    def __init__(self, school_repository: ISchoolRepository):
        self.school_repository = school_repository

    def execute(self, school_id: str) -> Result[DeleteSchoolResponse]:
        """
        Executes the deletion of a school if it has no associated students or invoices.

        Args:
            school_id (str): The unique identifier of the school to delete.

        Returns:
            Result[DeleteSchoolResponse]: Success result with deletion message or failure message.
        """
        try:
            if not school_id or not school_id.strip():
                return Result.fail("School ID is required.")

            logger.debug("Fetching school with id {}", school_id.strip())
            school = self.school_repository.get_by_id(school_id.strip())

            if not school:
                return Result.fail("School not found.")

            students_count = self.school_repository.get_count_students(
                school_id.strip()
            )
            if students_count > 0:
                return Result.fail("Cannot delete school. It has associated students.")

            invoices_count = self.school_repository.get_count_invoices(
                school_id.strip()
            )
            if invoices_count > 0:
                return Result.fail("Cannot delete school. It has associated invoices.")

            self.school_repository.delete(school_id.strip())

            logger.info("School deleted: {}", school_id.strip())
            return Result.ok(
                DeleteSchoolResponse(
                    id=school_id.strip(), message="School deleted successfully."
                )
            )
        except Exception as e:
            logger.error("Error deleting school: {}", e)
            return Result.fail(str(e))
