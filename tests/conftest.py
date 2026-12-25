import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import Config
from app.db.session import Base, get_db
from app.main import app

# Safety: never let tests touch the real database
if not Config.TEST_DATABASE_URL:
    raise RuntimeError("Set TEST_DATABASE_URL in .env to run the tests")
if Config.TEST_DATABASE_URL == Config.DATABASE_URL:
    raise RuntimeError("TEST_DATABASE_URL must be different from DATABASE_URL")

test_engine = create_engine(Config.TEST_DATABASE_URL)
TestingSessionLocal = sessionmaker(bind=test_engine)


@pytest.fixture(autouse=True)
def reset_db():
    Base.metadata.drop_all(bind=test_engine)    # clean start, even after a crashed run
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client():
    def override_get_db():
        with TestingSessionLocal() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def register_and_login(client):
    """Returns a function: register a user, log in, give back the auth header."""
    def _make(email: str, role: str, password: str = "12345678") -> dict:
        r = client.post("/auth/register", json={"email": email, "password": password, "role": role})
        assert r.status_code == 201, r.text
        r = client.post("/auth/login", json={"email": email, "password": password})
        assert r.status_code == 200, r.text
        return {"Authorization": f"Bearer {r.json()['access_token']}"}
    return _make