import pytest
from fastapi.testclient import TestClient
from application.config.containers import Container
from main import app


@pytest.fixture
def client():
    container = Container()
    container.wire(modules=["api.school_controller"])

    with TestClient(app) as c:
        yield c

    container.unwire()


class TestCreateSchoolIntegration:
    def test_create_school_returns_201(self, client):
        import uuid

        unique_suffix = str(uuid.uuid4())[:8]
        school_name = f"Escuela Integration {unique_suffix}"

        response = client.post(
            "/schools/",
            json={"name": school_name, "cct": f"CT{unique_suffix}"},
        )

        assert response.status_code == 201
        data = response.json()
        assert data["id"] is not None

    def test_create_school_and_get_by_id(self, client):
        import uuid

        unique_suffix = str(uuid.uuid4())[:8]
        school_name = f"Escuela GetById {unique_suffix}"

        create_response = client.post(
            "/schools/",
            json={"name": school_name, "cct": f"GB{unique_suffix}"},
        )

        assert create_response.status_code == 201
        school_id = create_response.json()["id"]

        get_response = client.get(f"/schools/{school_id}")

        assert get_response.status_code == 200
        data = get_response.json()
        assert data["id"] == school_id
