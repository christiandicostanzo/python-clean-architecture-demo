from abc import ABC, abstractmethod
from application.dtos.school_dtos import UpdateSchoolRequest
from application.result.result import Result


class IUpdateSchoolUseCase(ABC):
    @abstractmethod
    def execute(self, school_id: str, request: UpdateSchoolRequest) -> Result:
        pass
