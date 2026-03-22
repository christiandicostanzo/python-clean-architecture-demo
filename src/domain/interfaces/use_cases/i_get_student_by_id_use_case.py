from abc import ABC, abstractmethod
from application.result.result import Result


class IGetStudentByIdUseCase(ABC):
    @abstractmethod
    def execute(self, student_id: str) -> Result:
        pass
