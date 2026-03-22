from typing import TypeVar, Generic, Optional

T = TypeVar("T")


class Result(Generic[T]):
    def __init__(
        self,
        success: bool,
        value: Optional[T] = None,
        error: Optional[str] = None
    ):
        self._success = success
        self._value = value
        self._error = error

    @property
    def is_success(self) -> bool:
        return self._success

    @property
    def is_failure(self) -> bool:
        return not self._success

    @property
    def value(self) -> Optional[T]:
        return self._value

    @property
    def error(self) -> Optional[str]:
        return self._error

    @staticmethod
    def ok(value: T = None) -> "Result[T]":
        return Result(success=True, value=value)

    @staticmethod
    def fail(error: str) -> "Result[T]":
        return Result(success=False, error=error)
        