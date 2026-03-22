from dependency_injector import containers, providers
from dependency_injector.wiring import Provide, inject
from application.config.database import SessionLocal
from application.config.cache import get_redis_client
from infrastructure.repositories.student_repository import StudentRepository
from infrastructure.repositories.school_repository import SchoolRepository
from infrastructure.repositories.invoice_repository import InvoiceRepository
from infrastructure.cache.redis_cache import RedisCache
from application.use_cases.create_student_use_case import CreateStudentUseCase
from application.use_cases.create_school_use_case import CreateSchoolUseCase
from application.use_cases.get_school_by_id_use_case import GetSchoolByIdUseCase
from application.use_cases.get_student_by_id_use_case import GetStudentByIdUseCase
from application.use_cases.create_invoice_use_case import CreateInvoiceUseCase
from application.use_cases.get_invoice_by_id_use_case import GetInvoiceByIdUseCase
from application.use_cases.delete_school_use_case import DeleteSchoolUseCase
from application.use_cases.update_school_use_case import UpdateSchoolUseCase
from application.use_cases.get_school_account_statement_use_case import (
    GetSchoolAccountStatementUseCase,
)
from application.use_cases.get_student_account_statement_use_case import (
    GetStudentAccountStatementUseCase,
)
from application.use_cases.get_schools_list_use_case import GetSchoolsListUseCase
from application.use_cases.get_students_list_use_case import GetStudentsListUseCase
from domain.interfaces.use_cases.i_create_student_use_case import ICreateStudentUseCase
from domain.interfaces.use_cases.i_create_school_use_case import ICreateSchoolUseCase
from domain.interfaces.use_cases.i_get_school_by_id_use_case import (
    IGetSchoolByIdUseCase,
)
from domain.interfaces.use_cases.i_get_student_by_id_use_case import (
    IGetStudentByIdUseCase,
)
from domain.interfaces.use_cases.i_create_invoice_use_case import ICreateInvoiceUseCase
from domain.interfaces.use_cases.i_get_invoice_by_id_use_case import (
    IGetInvoiceByIdUseCase,
)
from domain.interfaces.use_cases.i_delete_school_use_case import IDeleteSchoolUseCase
from domain.interfaces.use_cases.i_update_school_use_case import IUpdateSchoolUseCase
from domain.interfaces.use_cases.i_get_account_statement_use_case import (
    IGetSchoolAccountStatementUseCase,
)
from domain.interfaces.use_cases.i_get_student_account_statement_use_case import (
    IGetStudentAccountStatementUseCase,
)
from domain.interfaces.use_cases.i_get_schools_list_use_case import (
    IGetSchoolsListUseCase,
)
from domain.interfaces.use_cases.i_get_students_list_use_case import (
    IGetStudentsListUseCase,
)

from infrastructure.cache.i_cache import ICache


class Container(containers.DeclarativeContainer):
    session = providers.Factory(SessionLocal)

    redis_client = providers.Singleton(get_redis_client)

    cache: providers.Provider[ICache] = providers.Singleton(
        RedisCache, redis_client=redis_client
    )

    student_repository = providers.Factory(StudentRepository, session=session)

    school_repository = providers.Factory(SchoolRepository, session=session)

    invoice_repository = providers.Factory(InvoiceRepository, session=session)

    create_student_use_case: providers.Provider[ICreateStudentUseCase] = (
        providers.Factory(
            CreateStudentUseCase,
            student_repository=student_repository,
            school_repository=school_repository,
            cache=cache,
        )
    )

    create_school_use_case: providers.Provider[ICreateSchoolUseCase] = (
        providers.Factory(
            CreateSchoolUseCase, school_repository=school_repository, cache=cache
        )
    )

    get_school_by_id_use_case: providers.Provider[IGetSchoolByIdUseCase] = (
        providers.Factory(GetSchoolByIdUseCase, school_repository=school_repository)
    )

    get_student_by_id_use_case: providers.Provider[IGetStudentByIdUseCase] = (
        providers.Factory(GetStudentByIdUseCase, student_repository=student_repository)
    )

    create_invoice_use_case: providers.Provider[ICreateInvoiceUseCase] = (
        providers.Factory(
            CreateInvoiceUseCase,
            invoice_repository=invoice_repository,
            student_repository=student_repository,
            cache=cache,
        )
    )

    get_invoice_by_id_use_case: providers.Provider[IGetInvoiceByIdUseCase] = (
        providers.Factory(GetInvoiceByIdUseCase, invoice_repository=invoice_repository)
    )

    delete_school_use_case: providers.Provider[IDeleteSchoolUseCase] = (
        providers.Factory(DeleteSchoolUseCase, school_repository=school_repository)
    )

    update_school_use_case: providers.Provider[IUpdateSchoolUseCase] = (
        providers.Factory(UpdateSchoolUseCase, school_repository=school_repository)
    )

    get_account_statement_use_case: providers.Provider[
        IGetSchoolAccountStatementUseCase
    ] = providers.Factory(
        GetSchoolAccountStatementUseCase,
        school_repository=school_repository,
        invoice_repository=invoice_repository,
        cache=cache,
    )

    get_student_account_statement_use_case: providers.Provider[
        IGetStudentAccountStatementUseCase
    ] = providers.Factory(
        GetStudentAccountStatementUseCase,
        student_repository=student_repository,
        invoice_repository=invoice_repository,
        cache=cache,
    )

    get_schools_list_use_case: providers.Provider[IGetSchoolsListUseCase] = (
        providers.Factory(
            GetSchoolsListUseCase, school_repository=school_repository, cache=cache
        )
    )

    get_students_list_use_case: providers.Provider[IGetStudentsListUseCase] = (
        providers.Factory(
            GetStudentsListUseCase, student_repository=student_repository, cache=cache
        )
    )
