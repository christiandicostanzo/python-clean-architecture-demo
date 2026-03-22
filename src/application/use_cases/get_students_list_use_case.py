import math
from domain.interfaces.repositories.i_student_repository import IStudentRepository
from domain.interfaces.use_cases.i_get_students_list_use_case import (
    IGetStudentsListUseCase,
)
from application.dtos.student_dtos import GetStudentsListRequest, StudentResponse
from application.dtos.pagination_dtos import PaginatedResult
from application.result.result import Result
from application.config.cache_prefixes import CachePrefixes
from infrastructure.cache.i_cache import ICache
from loguru import logger

CACHE_TTL = 600  # 10 minutes


class GetStudentsListUseCase(IGetStudentsListUseCase):
    def __init__(self, student_repository: IStudentRepository, cache: ICache):
        self.student_repository = student_repository
        self.cache = cache

    def execute(
        self, request: GetStudentsListRequest
    ) -> Result[PaginatedResult[StudentResponse]]:
        """
        Fetches a paginated list of students.

        Args:
            request (GetStudentsListRequest): DTO containing page and page_size parameters.

        Returns:
            Result[PaginatedResult[StudentResponse]]: Success result with paginated list of students or failure message.
        """
        try:
            logger.info(
                "Fetching students list: page={}, page_size={}",
                request.page,
                request.page_size,
            )

            if request.page < 1:
                request.page = 1

            if request.page_size < 0:
                return Result.fail("Page size must be at least 0.")

            if request.page_size > 10:
                request.page_size = 10

            cache_key = (
                f"{CachePrefixes.STUDENT_LIST}:{request.page}:{request.page_size}"
            )
            cached = self.cache.get(cache_key)
            if cached:
                logger.debug("Cache hit for key {}", cache_key)
                return Result.ok(PaginatedResult[StudentResponse](**cached))

            logger.debug("Cache miss for key {}", cache_key)

            students = self.student_repository.get_all_paginated(
                request.page, request.page_size
            )
            total_count = self.student_repository.get_total_count()

            total_pages = (
                math.ceil(total_count / request.page_size)
                if request.page_size > 0
                else 0
            )

            items = [StudentResponse.model_validate(student) for student in students]

            result = PaginatedResult(
                items=items,
                total_count=total_count,
                page=request.page,
                page_size=request.page_size,
                total_pages=total_pages,
            )

            self.cache.put(cache_key, result.model_dump(), CACHE_TTL)
            logger.debug("Cached result for key {}", cache_key)

            return Result.ok(result)
        except Exception as e:
            logger.error("Error fetching students list: {}", e)
            return Result.fail(str(e))
