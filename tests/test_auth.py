def test_register_client(client):
    r = client.post("/auth/register",json={"email": "sohaib@gmail.com", "password":"12345678", "role":"client"})
    assert r.status_code == 201
    assert r.json()["email"] == "sohaib@gmail.com"
    assert "hashed_password" not in r.json()

def test_register_duplicate_email(client):
    body = {"email": "sohaib@gmail.com", "password":"12345678", "role":"freelancer"}
    client.post("/auth/register",json=body)
    r = client.post("/auth/register",json=body)
    assert r.status_code == 409

def test_login_success(client):
    client.post("/auth/register", json={"email": "sohaib@gmail.com", "password": "12345678", "role": "client"})
    r = client.post("/auth/login", json={"email": "sohaib@gmail.com", "password": "12345678"})
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"
    assert "access_token" in r.json()

def test_login_wrong_password(client):
    client.post("/auth/register",json={"email": "sohaib@gmail.com", "password":"12345678", "role":"freelancer"})
    r = client.post("/auth/login", json={"email": "sohaib@gmail.com", "password":"abc12345"})
    assert r.status_code == 401

def test_me_requires_token(client):
    assert client.get("/users/me").status_code == 401