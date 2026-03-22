from abc import ABC, abstractmethod
from application.result.result import Result


class IGetSchoolByIdUseCase(ABC):
    @abstractmethod
    def execute(self, school_id: str) -> Result:
        pass
