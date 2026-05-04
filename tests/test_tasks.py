def register_and_login(client, username="testuser", password="testpass123"):
    client.post("/auth/register", json={
        "email": f"{username}@example.com",
        "username": username,
        "password": password,
    })
    resp = client.post("/auth/login", json={"username": username, "password": password})
    return resp.json()["access_token"]


def auth_headers(token):
    return {"Authorization": f"Bearer {token}"}


# ─── Auth tests ──────────────────────────────────────────────────────────────

def test_register(client):
    resp = client.post("/auth/register", json={
        "email": "new@example.com",
        "username": "newuser",
        "password": "securepass",
    })
    assert resp.status_code == 201
    assert resp.json()["username"] == "newuser"


def test_register_duplicate_email(client):
    client.post("/auth/register", json={"email": "dup@example.com", "username": "dup1", "password": "pass"})
    resp = client.post("/auth/register", json={"email": "dup@example.com", "username": "dup2", "password": "pass"})
    assert resp.status_code == 400


def test_login_success(client):
    client.post("/auth/register", json={"email": "login@example.com", "username": "loginuser", "password": "mypassword"})
    resp = client.post("/auth/login", json={"username": "loginuser", "password": "mypassword"})
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_login_wrong_password(client):
    client.post("/auth/register", json={"email": "wp@example.com", "username": "wpuser", "password": "correct"})
    resp = client.post("/auth/login", json={"username": "wpuser", "password": "wrong"})
    assert resp.status_code == 401


# ─── Task tests ──────────────────────────────────────────────────────────────

def test_create_task(client):
    token = register_and_login(client, "taskuser1", "pass1234")
    resp = client.post("/tasks", json={"title": "Buy groceries"}, headers=auth_headers(token))
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "Buy groceries"
    assert data["status"] == "todo"


def test_list_tasks(client):
    token = register_and_login(client, "listuser", "pass1234")
    client.post("/tasks", json={"title": "Task A"}, headers=auth_headers(token))
    client.post("/tasks", json={"title": "Task B"}, headers=auth_headers(token))
    resp = client.get("/tasks", headers=auth_headers(token))
    assert resp.status_code == 200
    assert len(resp.json()) >= 2


def test_get_task(client):
    token = register_and_login(client, "getuser", "pass1234")
    create_resp = client.post("/tasks", json={"title": "Specific Task"}, headers=auth_headers(token))
    task_id = create_resp.json()["id"]
    resp = client.get(f"/tasks/{task_id}", headers=auth_headers(token))
    assert resp.status_code == 200
    assert resp.json()["title"] == "Specific Task"


def test_update_task(client):
    token = register_and_login(client, "updateuser", "pass1234")
    create_resp = client.post("/tasks", json={"title": "Update me"}, headers=auth_headers(token))
    task_id = create_resp.json()["id"]
    resp = client.patch(f"/tasks/{task_id}", json={"status": "done"}, headers=auth_headers(token))
    assert resp.status_code == 200
    assert resp.json()["status"] == "done"


def test_delete_task(client):
    token = register_and_login(client, "deluser", "pass1234")
    create_resp = client.post("/tasks", json={"title": "Delete me"}, headers=auth_headers(token))
    task_id = create_resp.json()["id"]
    resp = client.delete(f"/tasks/{task_id}", headers=auth_headers(token))
    assert resp.status_code == 204
    resp2 = client.get(f"/tasks/{task_id}", headers=auth_headers(token))
    assert resp2.status_code == 404


def test_cannot_access_other_users_task(client):
    token_a = register_and_login(client, "usera", "passA1234")
    token_b = register_and_login(client, "userb", "passB1234")
    create_resp = client.post("/tasks", json={"title": "Private Task"}, headers=auth_headers(token_a))
    task_id = create_resp.json()["id"]
    resp = client.get(f"/tasks/{task_id}", headers=auth_headers(token_b))
    assert resp.status_code == 404


def test_unauthenticated_request(client):
    resp = client.get("/tasks")
    assert resp.status_code == 401
