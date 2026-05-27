import pytest
from fastapi.testclient import TestClient
from pathlib import Path
from unittest.mock import patch

from basics.main import app

TEST_DATA_DIR = Path("test_data")
TEST_DATA_FILE = TEST_DATA_DIR / "messages.sqlite"


@pytest.fixture(autouse=True)
def setup_and_teardown():
    TEST_DATA_DIR.mkdir(exist_ok=True)
    if TEST_DATA_FILE.exists():
        TEST_DATA_FILE.unlink()

    with (
        patch("basics.services.DATA_DIR", TEST_DATA_DIR),
        patch("basics.services.DATA_FILE", TEST_DATA_FILE),
    ):
        yield

    if TEST_DATA_FILE.exists():
        TEST_DATA_FILE.unlink()
    if TEST_DATA_DIR.exists():
        TEST_DATA_DIR.rmdir()


@pytest.fixture
def client():
    return TestClient(app)


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_message(client):
    data = {"user": "testuser", "message": "hello world"}
    response = client.post("/api/messages", json=data)
    assert response.status_code == 200
    res_data = response.json()
    assert res_data["status"] == "success"
    assert res_data["data"]["user"] == "testuser"
    assert "timestamp" in res_data["data"]


def test_analytics(client):
    # Create two messages
    client.post("/api/messages", json={"user": "u1", "message": "m1"})
    client.post("/api/messages", json={"user": "u2", "message": "m2"})

    response = client.get("/api/analytics")
    if response.status_code != 200:
        print("API ERROR:", response.json())
    assert response.status_code == 200
    res_data = response.json()

    assert len(res_data["data"]) >= 1
    assert sum(record["count"] for record in res_data["data"]) == 2


def test_ui_home(client):
    response = client.get("/")
    assert response.status_code == 200
    assert "Basics Message Board" in response.text
    assert "Post a Message" in response.text
    assert "/static/plotly-2.32.0.min.js" in response.text
    assert "cdn.plot.ly" not in response.text


def test_ui_analytics_empty(client):
    response = client.get("/analytics-ui")
    assert response.status_code == 200
    assert "No data available yet." in response.text


def test_ui_analytics_populated(client):
    # Post a message first
    client.post("/api/messages", json={"user": "u1", "message": "m1"})

    response = client.get("/analytics-ui")
    assert response.status_code == 200
    assert "No data available yet." not in response.text
    assert "Plotly.newPlot" in response.text
