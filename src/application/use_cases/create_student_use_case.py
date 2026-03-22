import re
from domain.interfaces.repositories.i_student_repository import IStudentRepository
from domain.interfaces.repositories.i_school_repository import ISchoolRepository
from domain.interfaces.use_cases.i_create_student_use_case import ICreateStudentUseCase
from application.dtos.student_dtos import CreateStudentRequest, StudentResponse
from application.result.result import Result
from domain.entities.student import Student
from application.config.cache_prefixes import CachePrefixes
from infrastructure.cache.i_cache import ICache
from loguru import logger


class CreateStudentUseCase(ICreateStudentUseCase):
    def __init__(
        self,
        student_repository: IStudentRepository,
        school_repository: ISchoolRepository,
        cache: ICache,
    ):
        self.student_repository = student_repository
        self.school_repository = school_repository
        self.cache = cache

    def execute(self, request: CreateStudentRequest) -> Result[StudentResponse]:
        """
        Executes the creation of a new student.

        Args:
            request (CreateStudentRequest): DTO containing student full name, CURP, email, and school ID.

        Returns:
            Result[StudentResponse]: Success result with created student data or failure message.
        """
        try:
            logger.info("Creating student: {}", request)

            if not request.full_name or not request.full_name.strip():
                return Result.fail("Full name is required.")

            if len(request.full_name.strip()) < 3:
                return Result.fail("Full name must be at least 3 characters long.")

            if len(request.full_name.strip()) > 100:
                return Result.fail("Full name must not exceed 100 characters.")

            if not request.curp or not request.curp.strip():
                return Result.fail("CURP is required.")

            if len(request.curp.strip()) != 18:
                return Result.fail("CURP must be exactly 18 characters.")

            if not request.email or not request.email.strip():
                return Result.fail("Email is required.")

            email_pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
            if not re.match(email_pattern, request.email.strip()):
                return Result.fail("Email format is invalid.")

            if len(request.email.strip()) > 150:
                return Result.fail("Email must not exceed 150 characters.")

            if not request.school_id or not request.school_id.strip():
                return Result.fail("School ID is required.")

            logger.debug(
                "Checking if school with id {} already exists",
                request.school_id.strip(),
            )
            school = self.school_repository.get_by_id(request.school_id.strip())
            if not school:
                return Result.fail("School not found.")

            existing_email = self.student_repository.get_by_email(request.email.strip())
            if existing_email:
                return Result.fail("A student with this email already exists.")

            existing_curp = self.student_repository.get_by_curp(request.curp.strip())
            if existing_curp:
                return Result.fail("A student with this CURP already exists.")

            new_student = Student(
                full_name=request.full_name.strip(),
                curp=request.curp.strip().upper(),
                email=request.email.strip().lower(),
                school_id=request.school_id.strip(),
            )

            student = self.student_repository.create(new_student)

            # Invalidate student list cache
            self.cache.delete_by_pattern(f"{CachePrefixes.STUDENT_LIST}:*")
            logger.debug("Invalidated student list cache")

            logger.info("Student created: {}", student)
            return Result.ok(StudentResponse.model_validate(student))
        except Exception as e:
            logger.error("Error creating student: {}", e)
            return Result.fail(str(e))
