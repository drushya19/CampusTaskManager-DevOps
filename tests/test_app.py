
import pytest
from app import app, init_db

@pytest.fixture
def client(tmp_path):
    app.config["TESTING"] = True

    import app as application
    application.DATABASE = str(tmp_path / "test.db")

    init_db()

    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get("/")
    assert response.status_code == 200

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_get_tasks(client):
    response = client.get("/tasks")
    assert response.status_code == 200

def test_add_task(client):
    response = client.post(
        "/tasks",
        json={"title": "Complete DevOps project"}
    )
    assert response.status_code == 201
