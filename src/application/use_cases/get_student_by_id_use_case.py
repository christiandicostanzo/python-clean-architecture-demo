from domain.interfaces.repositories.i_student_repository import IStudentRepository
from domain.interfaces.use_cases.i_get_student_by_id_use_case import (
    IGetStudentByIdUseCase,
)
from application.dtos.student_dtos import GetStudentByIdResponse
from application.result.result import Result
from loguru import logger


class GetStudentByIdUseCase(IGetStudentByIdUseCase):
    def __init__(self, student_repository: IStudentRepository):
        self.student_repository = student_repository

    def execute(self, student_id: str) -> Result[GetStudentByIdResponse]:
        """
        Fetches a student by its unique identifier.

        Args:
            student_id (str): The unique identifier of the student.

        Returns:
            Result[GetStudentByIdResponse]: Success result with student data or failure message.
        """
        try:
            if not student_id or not student_id.strip():
                return Result.fail("Student ID is required.")

            logger.debug("Fetching student with id {}", student_id.strip())
            student = self.student_repository.get_by_id(student_id.strip())

            if not student:
                return Result.fail("Student not found.")

            return Result.ok(GetStudentByIdResponse.model_validate(student))
        except Exception as e:
            logger.error("Error fetching student: {}", e)
            return Result.fail(str(e))
