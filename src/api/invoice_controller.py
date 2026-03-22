from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from dependency_injector.wiring import Provide, inject
from application.config.containers import Container
from application.dtos.invoice_dtos import (
    CreateInvoiceRequest,
    CreateInvoiceResponse,
    GetInvoiceByIdResponse,
)
from domain.interfaces.use_cases.i_create_invoice_use_case import ICreateInvoiceUseCase
from domain.interfaces.use_cases.i_get_invoice_by_id_use_case import (
    IGetInvoiceByIdUseCase,
)
from loguru import logger

router = APIRouter(prefix="/invoices", tags=["Invoices"])


@router.post("/", response_model=CreateInvoiceResponse, status_code=201)
@inject
def create_invoice(
    request: CreateInvoiceRequest,
    use_case: ICreateInvoiceUseCase = Depends(
        Provide[Container.create_invoice_use_case]
    ),
):
    logger.debug("POST /invoices/ - Creating invoice")
    result = use_case.execute(request)
    if result.is_failure:
        return JSONResponse(status_code=400, content={"error": result.error})
    return result.value


@router.get("/{invoice_id}", response_model=GetInvoiceByIdResponse)
@inject
def get_invoice_by_id(
    invoice_id: str,
    use_case: IGetInvoiceByIdUseCase = Depends(
        Provide[Container.get_invoice_by_id_use_case]
    ),
):
    logger.debug("GET /invoices/{} - Fetching invoice by id", invoice_id)
    result = use_case.execute(invoice_id)
    if result.is_failure:
        return JSONResponse(status_code=404, content={"error": result.error})
    return result.value
