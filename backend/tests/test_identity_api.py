from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, get_db
from app.main import app
from app.models import University

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSession = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@pytest.fixture(autouse=True)
def database() -> Generator[None, None, None]:
    Base.metadata.create_all(engine)
    with TestingSession() as session:
        session.add(University(name="Kampuzen Test University", slug="ktu", email_domain="ktu.edu.ng"))
        session.commit()
    yield
    Base.metadata.drop_all(engine)


@pytest.fixture
def client() -> Generator[TestClient, None, None]:
    def override_get_db() -> Generator[Session, None, None]:
        with TestingSession() as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()


def register(client: TestClient, email: str = "student@ktu.edu.ng") -> dict:
    response = client.post(
        "/api/v1/auth/register",
        json={
            "email": email,
            "password": "a-strong-password-1",
            "university_slug": "ktu",
            "legal_name": "Ada Example",
            "matriculation_reference": "KTU/2026/0001",
        },
    )
    assert response.status_code == 201, response.text
    return response.json()


def login(client: TestClient, email: str = "student@ktu.edu.ng") -> str:
    response = client.post("/api/v1/auth/login", json={"email": email, "password": "a-strong-password-1"})
    assert response.status_code == 200, response.text
    return response.json()["access_token"]


def auth_header(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def test_registration_creates_pending_user_with_verification_record(client: TestClient) -> None:
    user = register(client)
    assert user["status"] == "pending_verification"
    assert user["email"] == "student@ktu.edu.ng"
    assert "legal_name" not in user

    token = login(client)
    records = client.get("/api/v1/identity/verification", headers=auth_header(token)).json()
    assert len(records) == 1
    assert records[0]["status"] == "pending"
    assert records[0]["method"] == "manual_review"


def test_registration_rejects_duplicate_email_and_unknown_university(client: TestClient) -> None:
    register(client)
    duplicate = client.post(
        "/api/v1/auth/register",
        json={
            "email": "student@ktu.edu.ng",
            "password": "a-strong-password-1",
            "university_slug": "ktu",
            "legal_name": "Ada Example",
        },
    )
    assert duplicate.status_code == 409

    unknown = client.post(
        "/api/v1/auth/register",
        json={
            "email": "other@example.edu",
            "password": "a-strong-password-1",
            "university_slug": "missing",
            "legal_name": "Other Student",
        },
    )
    assert unknown.status_code == 404


def test_login_rejects_wrong_password_and_protected_routes_require_auth(client: TestClient) -> None:
    register(client)
    bad = client.post("/api/v1/auth/login", json={"email": "student@ktu.edu.ng", "password": "wrong-password"})
    assert bad.status_code == 401

    assert client.get("/api/v1/profiles/me").status_code == 401
    assert client.get("/api/v1/identity/verification").status_code == 401


def test_public_profile_never_exposes_private_identity(client: TestClient) -> None:
    register(client)
    token = login(client)

    created = client.post(
        "/api/v1/profiles",
        headers=auth_header(token),
        json={"handle": "campus-learner", "bio": "Second year, computer science.", "visibility_mode": "pseudonymous"},
    )
    assert created.status_code == 201, created.text
    body = created.json()

    assert body["handle"] == "campus-learner"
    assert body["visibility_mode"] == "pseudonymous"
    assert body["university_slug"] == "ktu"
    for private_field in ("legal_name", "matriculation_reference", "verified_email", "email", "user_id"):
        assert private_field not in body

    public = client.get("/api/v1/profiles/campus-learner")
    assert public.status_code == 200
    for private_field in ("legal_name", "matriculation_reference", "verified_email", "email", "user_id"):
        assert private_field not in public.json()


def test_alias_uniqueness_and_privacy_mode_update(client: TestClient) -> None:
    register(client)
    token = login(client)
    client.post("/api/v1/profiles", headers=auth_header(token), json={"handle": "shared-handle"})

    register(client, email="second@ktu.edu.ng")
    second_token = login(client, email="second@ktu.edu.ng")
    conflict = client.post("/api/v1/profiles", headers=auth_header(second_token), json={"handle": "shared-handle"})
    assert conflict.status_code == 409

    updated = client.patch(
        "/api/v1/profiles/me/privacy",
        headers=auth_header(token),
        json={"visibility_mode": "anonymous"},
    )
    assert updated.status_code == 200
    assert updated.json()["visibility_mode"] == "anonymous"


def test_verification_records_are_scoped_to_the_authenticated_account(client: TestClient) -> None:
    register(client)
    first_token = login(client)

    register(client, email="second@ktu.edu.ng")
    second_token = login(client, email="second@ktu.edu.ng")

    client.post("/api/v1/identity/verification", headers=auth_header(second_token), json={"method": "email_domain"})

    first_records = client.get("/api/v1/identity/verification", headers=auth_header(first_token)).json()
    second_records = client.get("/api/v1/identity/verification", headers=auth_header(second_token)).json()

    assert len(first_records) == 1
    assert len(second_records) == 2
