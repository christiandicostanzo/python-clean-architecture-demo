import uuid
import pytest
from domain.entities.school import School
from domain.interfaces.repositories.i_school_repository import ISchoolRepository
from application.use_cases.create_school_use_case import CreateSchoolUseCase
from application.dtos.school_dtos import CreateSchoolRequest


class MockSchoolRepository(ISchoolRepository):
    def __init__(self):
        self.schools: list[School] = []

    def create(self, school: School) -> School:
        school.id = str(uuid.uuid4())
        self.schools.append(school)
        return school

    def get_by_id(self, school_id: str) -> School | None:
        return next((s for s in self.schools if s.id == school_id), None)

    def get_by_cct(self, cct: str) -> School | None:
        return next((s for s in self.schools if s.cct == cct), None)

    def get_count_students(self, school_id: str) -> int:
        return 0

    def get_count_invoices(self, school_id: str) -> int:
        return 0

    def delete(self, school_id: str) -> bool:
        school = self.get_by_id(school_id)
        if school:
            self.schools.remove(school)
            return True
        return False

    def update(self, school: School) -> School:
        for i, s in enumerate(self.schools):
            if s.id == school.id:
                self.schools[i] = school
                return school
        return school


@pytest.fixture
def mock_school_repository():
    return MockSchoolRepository()


@pytest.fixture
def create_school_use_case(mock_school_repository):
    return CreateSchoolUseCase(school_repository=mock_school_repository)


class TestCreateSchoolUseCase:
    def test_create_school_successfully(self, create_school_use_case):
        request = CreateSchoolRequest(name="Escuela Primaria Test", cct="ABC1234567")
        result = create_school_use_case.execute(request)

        assert result.is_success
        assert result.value.name == "Escuela Primaria Test"
        assert result.value.cct == "ABC1234567"
        assert result.value.id is not None

    def test_create_school_without_cct(self, create_school_use_case):
        request = CreateSchoolRequest(name="Escuela Sin CCT")
        result = create_school_use_case.execute(request)

        assert result.is_failure

    def test_create_school_duplicate_cct_fails(
        self, create_school_use_case, mock_school_repository
    ):
        first_request = CreateSchoolRequest(name="Escuela 1", cct="DUPLICATE1")
        create_school_use_case.execute(first_request)

        second_request = CreateSchoolRequest(name="Escuela 2", cct="DUPLICATE1")
        result = create_school_use_case.execute(second_request)

        assert result.is_failure
        assert result.error == "A school with this CCT already exists."
