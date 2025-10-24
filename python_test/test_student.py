import sys, os, pytest
from fastapi.testclient import TestClient

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.main import app
from app import auth

def override_get_current_user():
    """Return a dummy authenticated admin user."""
    class DummyUser:
        id = 1
        usr_id = "user_1"
        username = "testuser"
        role = "admin"
    return DummyUser()

app.dependency_overrides[auth.get_current_user] = override_get_current_user

client = TestClient(app)

def test_create_student():
    """Create a student record."""
    data = {"name": "John Doe", "roll_no": "1001", "class_id": 1, "user_id": 1}
    r = client.post("/students/", json=data)
    assert r.status_code in (200, 201)
    body = r.json()
    assert "id" in body
    assert body["name"] == "John Doe"

def test_get_students():
    """List all students."""
    r = client.get("/students/")
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_get_student_by_id():
    """Retrieve one student."""
    s = client.post("/students/", json={"name": "Alice", "roll_no": "2002", "class_id": 1, "user_id": 1}).json()
    r = client.get(f"/students/{s['id']}")
    assert r.status_code == 200
    body = r.json()
    assert body["id"] == s["id"]
    assert body["name"] == "Alice"

def test_update_student():
    """Update a student's info."""
    s = client.post("/students/", json={"name": "Bob", "roll_no": "3003", "class_id": 1, "user_id": 1}).json()
    update = {"name": "Bob Updated", "roll_no": "3004", "class_id": 1, "user_id": 1}
    r = client.put(f"/students/{s['id']}", json=update)
    assert r.status_code in (200, 202)
    assert r.json()["name"] == "Bob Updated"


def test_delete_student():
    """Delete a student."""
    s = client.post("/students/", json={"name": "Temp", "roll_no": "T001", "class_id": 1, "user_id": 1}).json()
    r = client.delete(f"/students/{s['id']}")
    assert r.status_code in (200, 204)

@pytest.fixture(scope="session", autouse=True)
def cleanup_db():
    db_path = os.path.join(os.getcwd(), "app", "student.db")
    if os.path.exists(db_path):
        os.remove(db_path)
    yield
    if os.path.exists(db_path):
        os.remove(db_path)
