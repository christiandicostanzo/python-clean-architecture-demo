from abc import ABC, abstractmethod
from application.dtos.student_dtos import GetStudentsListRequest, StudentResponse
from application.dtos.pagination_dtos import PaginatedResult
from application.result.result import Result


class IGetStudentsListUseCase(ABC):
    @abstractmethod
    def execute(
        self, request: GetStudentsListRequest
    ) -> Result[PaginatedResult[StudentResponse]]:
        pass
