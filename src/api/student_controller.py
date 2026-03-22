from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from dependency_injector.wiring import Provide, inject
from application.config.containers import Container
from application.dtos.student_dtos import (
    CreateStudentRequest,
    StudentResponse,
    GetStudentByIdResponse,
    GetStudentsListRequest,
)
from application.dtos.pagination_dtos import PaginatedResult
from application.dtos.student_account_statement_dtos import (
    StudentAccountStatementRequest,
    StudentAccountStatementResponse,
)
from domain.interfaces.use_cases.i_create_student_use_case import ICreateStudentUseCase
from domain.interfaces.use_cases.i_get_student_by_id_use_case import (
    IGetStudentByIdUseCase,
)
from domain.interfaces.use_cases.i_get_student_account_statement_use_case import (
    IGetStudentAccountStatementUseCase,
)
from domain.interfaces.use_cases.i_get_students_list_use_case import (
    IGetStudentsListUseCase,
)
from loguru import logger

router = APIRouter(prefix="/students", tags=["Students"])


@router.get("/", response_model=PaginatedResult[StudentResponse])
@inject
def get_students_list(
    page: int = 1,
    page_size: int = 10,
    use_case: IGetStudentsListUseCase = Depends(
        Provide[Container.get_students_list_use_case]
    ),
):
    logger.debug("GET /students/ - Fetching students list")
    request = GetStudentsListRequest(page=page, page_size=page_size)
    result = use_case.execute(request)
    if result.is_failure:
        return JSONResponse(status_code=400, content={"error": result.error})
    return result.value


@router.post("/", response_model=StudentResponse, status_code=201)
@inject
def create_student(
    request: CreateStudentRequest,
    use_case: ICreateStudentUseCase = Depends(
        Provide[Container.create_student_use_case]
    ),
):
    logger.debug("POST /students/ - Creating student")
    result = use_case.execute(request)
    if result.is_failure:
        return JSONResponse(status_code=400, content={"error": result.error})
    return result.value


@router.get("/{student_id}", response_model=GetStudentByIdResponse)
@inject
def get_student_by_id(
    student_id: str,
    use_case: IGetStudentByIdUseCase = Depends(
        Provide[Container.get_student_by_id_use_case]
    ),
):
    logger.debug("GET /students/{} - Fetching student by id", student_id)
    result = use_case.execute(student_id)
    if result.is_failure:
        return JSONResponse(status_code=404, content={"error": result.error})
    return result.value


@router.get(
    "/{student_id}/account_statement", response_model=StudentAccountStatementResponse
)
@inject
def get_student_account_statement(
    student_id: str,
    use_case: IGetStudentAccountStatementUseCase = Depends(
        Provide[Container.get_student_account_statement_use_case]
    ),
):
    logger.debug(
        "GET /students/{}/account_statement - Fetching account statement", student_id
    )
    request = StudentAccountStatementRequest(student_id=student_id)
    result = use_case.execute(request)
    if result.is_failure:
        return JSONResponse(status_code=404, content={"error": result.error})
    return result.value
