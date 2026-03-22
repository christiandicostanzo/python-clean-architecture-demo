from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from dependency_injector.wiring import Provide, inject
from application.config.containers import Container
from application.dtos.school_dtos import (
    CreateSchoolRequest,
    SchoolResponse,
    DeleteSchoolResponse,
    UpdateSchoolRequest,
    GetSchoolsListRequest,
)
from application.dtos.pagination_dtos import PaginatedResult
from application.dtos.school_account_statement_dtos import (
    SchoolAccountStatementRequest,
    SchoolAccountStatementResponse,
)
from domain.interfaces.use_cases.i_create_school_use_case import ICreateSchoolUseCase
from domain.interfaces.use_cases.i_get_school_by_id_use_case import (
    IGetSchoolByIdUseCase,
)
from domain.interfaces.use_cases.i_delete_school_use_case import IDeleteSchoolUseCase
from domain.interfaces.use_cases.i_update_school_use_case import IUpdateSchoolUseCase
from domain.interfaces.use_cases.i_get_account_statement_use_case import (
    IGetSchoolAccountStatementUseCase,
)
from domain.interfaces.use_cases.i_get_schools_list_use_case import (
    IGetSchoolsListUseCase,
)
from loguru import logger

router = APIRouter(prefix="/schools", tags=["Schools"])


@router.get("/", response_model=PaginatedResult[SchoolResponse])
@inject
def get_schools_list(
    page: int = 1,
    page_size: int = 10,
    use_case: IGetSchoolsListUseCase = Depends(
        Provide[Container.get_schools_list_use_case]
    ),
):
    logger.debug("GET /schools/ - Fetching schools list")
    request = GetSchoolsListRequest(page=page, page_size=page_size)
    result = use_case.execute(request)
    if result.is_failure:
        return JSONResponse(status_code=400, content={"error": result.error})
    return result.value


@router.get("/{school_id}", response_model=SchoolResponse)
@inject
def get_school_by_id(
    school_id: str,
    use_case: IGetSchoolByIdUseCase = Depends(
        Provide[Container.get_school_by_id_use_case]
    ),
):
    logger.debug("GET /schools/{} - Fetching school by id", school_id)
    result = use_case.execute(school_id)
    if result.is_failure:
        return JSONResponse(status_code=404, content={"error": result.error})
    return result.value


@router.post("/", response_model=SchoolResponse, status_code=201)
@inject
def create_school(
    request: CreateSchoolRequest,
    use_case: ICreateSchoolUseCase = Depends(Provide[Container.create_school_use_case]),
):
    logger.debug("POST /schools/ - Creating school")
    result = use_case.execute(request)
    if result.is_failure:
        return JSONResponse(status_code=400, content={"error": result.error})
    return result.value


@router.put("/{school_id}", response_model=SchoolResponse)
@inject
def update_school(
    school_id: str,
    request: UpdateSchoolRequest,
    use_case: IUpdateSchoolUseCase = Depends(Provide[Container.update_school_use_case]),
):
    logger.debug("PUT /schools/{} - Updating school", school_id)
    result = use_case.execute(school_id, request)
    if result.is_failure:
        return JSONResponse(status_code=400, content={"error": result.error})
    return result.value


@router.delete("/{school_id}", response_model=DeleteSchoolResponse)
@inject
def delete_school(
    school_id: str,
    use_case: IDeleteSchoolUseCase = Depends(Provide[Container.delete_school_use_case]),
):
    logger.debug("DELETE /schools/{} - Deleting school", school_id)
    result = use_case.execute(school_id)
    if result.is_failure:
        return JSONResponse(status_code=400, content={"error": result.error})
    return result.value


@router.get(
    "/{school_id}/account_statement", response_model=SchoolAccountStatementResponse
)
@inject
def get_account_statement(
    school_id: str,
    use_case: IGetSchoolAccountStatementUseCase = Depends(
        Provide[Container.get_account_statement_use_case]
    ),
):
    logger.debug(
        "GET /schools/{}/account_statement - Fetching account statement", school_id
    )
    request = SchoolAccountStatementRequest(school_id=school_id)
    result = use_case.execute(request)
    if result.is_failure:
        return JSONResponse(status_code=404, content={"error": result.error})
    return result.value
