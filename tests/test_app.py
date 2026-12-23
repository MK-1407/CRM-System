import pytest
from app import app as flask_app

@pytest.fixture()
def client(tmp_path):
    flask_app.config.update(TESTING=True, DATABASE=str(tmp_path / "test.db"), SECRET_KEY="test")
    with flask_app.test_client() as client:
        yield client

def login(client, username="admin", password="admin123"):
    return client.post("/login", data={"username": username, "password": password}, follow_redirects=True)

def test_login_and_dashboard(client):
    response = login(client)
    assert response.status_code == 200
    assert b"Dashboard" in response.data

def test_invalid_login(client):
    response = client.post("/login", data={"username": "admin", "password": "wrong"})
    assert b"Invalid username or password" in response.data

def test_customer_create_search_delete(client):
    login(client)
    response = client.post("/customers", data={"name": "Asha Sharma", "email": "asha@example.com", "company": "ABC"}, follow_redirects=True)
    assert b"Asha Sharma" in response.data
    response = client.get("/customers?q=Asha")
    assert b"Asha Sharma" in response.data
    response = client.post("/customers/1/delete", follow_redirects=True)
    assert b"Asha Sharma" not in response.data

def test_lead_conversion(client):
    login(client)
    client.post("/leads", data={"name": "Ravi Kumar", "email": "ravi@example.com", "source": "Website"}, follow_redirects=True)
    response = client.post("/leads/1/convert", follow_redirects=True)
    assert b"Ravi Kumar" in response.data

def test_task_completion(client):
    login(client)
    client.post("/tasks", data={"title": "Call customer", "priority": "High"}, follow_redirects=True)
    response = client.post("/tasks/1/complete", follow_redirects=True)
    assert b"Completed" in response.data

def test_sales_user_cannot_open_admin_users(client):
    login(client)
    client.post("/admin/users", data={"username": "sales1", "password": "pass123", "role": "sales"})
    client.get("/logout")
    login(client, "sales1", "pass123")
    response = client.get("/admin/users", follow_redirects=True)
    assert b"Administrator access required" in response.data
