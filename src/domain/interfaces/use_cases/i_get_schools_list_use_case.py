from abc import ABC, abstractmethod
from application.dtos.school_dtos import GetSchoolsListRequest
from application.dtos.pagination_dtos import PaginatedResult
from application.dtos.school_dtos import SchoolResponse
from application.result.result import Result


class IGetSchoolsListUseCase(ABC):
    @abstractmethod
    def execute(
        self, request: GetSchoolsListRequest
    ) -> Result[PaginatedResult[SchoolResponse]]:
        pass
