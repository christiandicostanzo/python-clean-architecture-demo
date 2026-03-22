from abc import ABC, abstractmethod
from application.result.result import Result


class IGetSchoolAccountStatementUseCase(ABC):
    @abstractmethod
    def execute(self, request) -> Result:
        pass
