from pydantic import BaseModel
from typing import List, Generic, TypeVar

T = TypeVar("T")


class PaginatedResult(BaseModel, Generic[T]):
    items: List[T]
    total_count: int
    page: int
    page_size: int
    total_pages: int
