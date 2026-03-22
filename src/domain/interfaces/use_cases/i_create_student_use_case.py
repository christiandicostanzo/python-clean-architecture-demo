from abc import ABC, abstractmethod
from application.dtos.student_dtos import CreateStudentRequest, StudentResponse
from application.result.result import Result


class ICreateStudentUseCase(ABC):
    @abstractmethod
    def execute(self, request: CreateStudentRequest) -> Result[StudentResponse]:
        pass
