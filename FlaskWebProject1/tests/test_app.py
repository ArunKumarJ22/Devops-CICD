import pytest
from FlaskWebProject1.app import app


@pytest.fixture
def client():
    """Set up the Flask test client."""
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


# ── Home ──────────────────────────────────────────────────────────────────────

def test_home_returns_200(client):
    response = client.get("/")
    assert response.status_code == 200


def test_home_contains_instance_label(client):
    response = client.get("/")
    # The home page renders the INSTANCE_NAME env var; default is 'flask-app'
    assert b"flask-app" in response.data


def test_home_contains_status_pill(client):
    response = client.get("/")
    assert b"running" in response.data


# ── /hello/<name> ─────────────────────────────────────────────────────────────

def test_hello_returns_200(client):
    response = client.get("/hello/Arun")
    assert response.status_code == 200


def test_hello_json_message(client):
    response = client.get("/hello/Arun")
    data = response.get_json()
    assert data["message"] == "Hello, Arun!"


def test_hello_json_has_data_key(client):
    response = client.get("/hello/Arun")
    data = response.get_json()
    assert "data" in data


# ── /add/<a>/<b> ──────────────────────────────────────────────────────────────

def test_add_correct_result(client):
    response = client.get("/add/5/3")
    assert response.get_json()["result"] == 8


def test_add_zero(client):
    response = client.get("/add/0/0")
    assert response.get_json()["result"] == 0


def test_add_negative_numbers_not_routed(client):
    # Flask's <int:x> URL converter does not match negative numbers in paths.
    # Passing a negative value returns 404 — this is expected Flask behaviour.
    response = client.get("/add/-4/4")
    assert response.status_code == 404


# ── /data ─────────────────────────────────────────────────────────────────────

def test_data_returns_200(client):
    assert client.get("/data").status_code == 200


def test_data_has_all_keys(client):
    data = client.get("/data").get_json()
    assert "fruit" in data
    assert "animal" in data
    assert "color" in data


def test_data_fruit_is_valid(client):
    fruit = client.get("/data").get_json()["fruit"]
    assert fruit in ["apple", "banana", "cherry"]


def test_data_animal_is_valid(client):
    animal = client.get("/data").get_json()["animal"]
    assert animal in ["dog", "cat", "mouse"]


def test_data_color_is_valid(client):
    color = client.get("/data").get_json()["color"]
    assert color in ["red", "green", "blue"]


# ── /health ───────────────────────────────────────────────────────────────────

def test_health_returns_200(client):
    assert client.get("/health").status_code == 200


def test_health_json_status_ok(client):
    data = client.get("/health").get_json()
    assert data["status"] == "ok"


def test_health_has_instance_and_version(client):
    data = client.get("/health").get_json()
    assert "instance" in data
    assert "version" in data


# ── /version ──────────────────────────────────────────────────────────────────

def test_version_returns_200(client):
    assert client.get("/version").status_code == 200


def test_version_has_instance_and_version_keys(client):
    data = client.get("/version").get_json()
    assert "instance" in data
    assert "version" in data


# ── /mysql-time (no DB in unit tests — expect graceful 500) ───────────────────

def test_mysql_time_returns_json(client):
    response = client.get("/mysql-time")
    # Without a real DB this should return 500 with an error key — not crash
    assert response.status_code in (200, 500)
    data = response.get_json()
    assert data is not None
    assert "status" in data


# ── 404 ───────────────────────────────────────────────────────────────────────

def test_nonexistent_route_returns_404(client):
    assert client.get("/nonexistent").status_code == 404
