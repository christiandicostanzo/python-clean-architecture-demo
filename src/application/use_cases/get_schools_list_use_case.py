import math
from domain.interfaces.repositories.i_school_repository import ISchoolRepository
from domain.interfaces.use_cases.i_get_schools_list_use_case import (
    IGetSchoolsListUseCase,
)
from application.dtos.school_dtos import GetSchoolsListRequest, SchoolResponse
from application.dtos.pagination_dtos import PaginatedResult
from application.result.result import Result
from application.config.cache_prefixes import CachePrefixes
from infrastructure.cache.i_cache import ICache
from loguru import logger

CACHE_TTL = 600  # 10 minutes


class GetSchoolsListUseCase(IGetSchoolsListUseCase):
    def __init__(self, school_repository: ISchoolRepository, cache: ICache):
        self.school_repository = school_repository
        self.cache = cache

    def execute(
        self, request: GetSchoolsListRequest
    ) -> Result[PaginatedResult[SchoolResponse]]:
        """
        Fetches a paginated list of schools.

        Args:
            request (GetSchoolsListRequest): DTO containing page and page_size parameters.

        Returns:
            Result[PaginatedResult[SchoolResponse]]: Success result with paginated list of schools or failure message.
        """
        try:
            logger.info(
                "Fetching schools list: page={}, page_size={}",
                request.page,
                request.page_size,
            )

            if request.page < 1:
                request.page = 1

            if request.page_size < 0:
                return Result.fail("Page size must be at least 0.")

            if request.page_size > 10:
                request.page_size = 10  # Avoid memory and database overload

            cache_key = (
                f"{CachePrefixes.SCHOOL_LIST}:{request.page}:{request.page_size}"
            )
            cached = self.cache.get(cache_key)
            if cached:
                logger.debug("Cache hit for key {}", cache_key)
                return Result.ok(PaginatedResult[SchoolResponse](**cached))

            logger.debug("Cache miss for key {}", cache_key)

            schools = self.school_repository.get_all_paginated(
                request.page, request.page_size
            )

            total_count = self.school_repository.get_total_count()

            total_pages = (
                math.ceil(total_count / request.page_size)
                if request.page_size > 0
                else 0
            )

            items = [SchoolResponse.model_validate(school) for school in schools]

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
            logger.error("Error fetching schools list: {}", e)
            return Result.fail(str(e))
