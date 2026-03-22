from abc import ABC, abstractmethod
from application.dtos.school_dtos import CreateSchoolRequest
from application.result.result import Result


class ICreateSchoolUseCase(ABC):
    @abstractmethod
    def execute(self, request: CreateSchoolRequest) -> Result:
        pass
