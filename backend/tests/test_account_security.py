from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.db import Base, get_db
from app.main import app
from app.models import AuditLog, PrivateIdentity, User
from app.routers import auth as auth_router
from app.security import hash_reset_token

engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


@pytest.fixture(autouse=True)
def database() -> Generator[None, None, None]:
    Base.metadata.create_all(engine)
    with TestingSession() as session:
        from app.models import University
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


def auth_header(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def register_and_login(client: TestClient, email: str = "student@ktu.edu.ng", device_name: str = "Collins laptop") -> str:
    response = client.post("/api/v1/auth/register", json={"email": email, "password": "a-strong-password-1", "university_slug": "ktu", "legal_name": "Ada Example"})
    assert response.status_code == 201
    login = client.post("/api/v1/auth/login", json={"email": email, "password": "a-strong-password-1", "device_name": device_name})
    assert login.status_code == 200
    return login.json()["access_token"]


def test_sessions_are_device_labelled_and_revocable(client: TestClient) -> None:
    token = register_and_login(client)
    sessions = client.get("/api/v1/auth/sessions", headers=auth_header(token))
    assert sessions.status_code == 200
    session = sessions.json()[0]
    assert session["device_name"] == "Collins laptop"
    assert session["revoked_at"] is None

    revoked = client.delete(f"/api/v1/auth/sessions/{session['id']}", headers=auth_header(token))
    assert revoked.status_code == 204
    assert client.get("/api/v1/auth/me", headers=auth_header(token)).status_code == 401


def test_password_recovery_revokes_old_sessions(monkeypatch: pytest.MonkeyPatch, client: TestClient) -> None:
    token = register_and_login(client)
    fixed_token = "fixed-reset-token-for-test-123456"
    monkeypatch.setattr(auth_router, "new_reset_token", lambda: fixed_token)

    request = client.post("/api/v1/auth/password-reset/request", json={"email": "student@ktu.edu.ng"})
    assert request.status_code == 202
    confirm = client.post("/api/v1/auth/password-reset/confirm", json={"token": fixed_token, "new_password": "a-new-strong-password-1"})
    assert confirm.status_code == 204
    assert client.get("/api/v1/auth/me", headers=auth_header(token)).status_code == 401

    login = client.post("/api/v1/auth/login", json={"email": "student@ktu.edu.ng", "password": "a-new-strong-password-1"})
    assert login.status_code == 200
    replay = client.post("/api/v1/auth/password-reset/confirm", json={"token": fixed_token, "new_password": "another-password-1"})
    assert replay.status_code == 400


def test_password_reset_request_is_generic_for_unknown_email(client: TestClient) -> None:
    response = client.post("/api/v1/auth/password-reset/request", json={"email": "missing@ktu.edu.ng"})
    assert response.status_code == 202
    assert response.json()["detail"] == "If an account exists, password recovery instructions will be sent."


def test_account_deletion_scrubs_identity_and_retains_audit_event(client: TestClient) -> None:
    token = register_and_login(client)
    client.post("/api/v1/profiles", headers=auth_header(token), json={"handle": "deletable-student", "bio": "temporary"})

    deleted = client.request("DELETE", "/api/v1/auth/account", headers=auth_header(token), json={"password": "a-strong-password-1"})
    assert deleted.status_code == 204
    assert client.get("/api/v1/auth/me", headers=auth_header(token)).status_code == 401
    assert client.get("/api/v1/profiles/deletable-student").status_code == 404

    with TestingSession() as session:
        user = session.scalar(select(User).where(User.email == "student@ktu.edu.ng"))
        assert user is not None
        assert user.status == "deleted"
        private = session.scalar(select(PrivateIdentity).where(PrivateIdentity.user_id == user.id))
        assert private is not None
        assert private.legal_name is None
        audit = session.scalar(select(AuditLog).where(AuditLog.action == "identity.account_deleted"))
        assert audit is not None
        assert audit.target_id == user.id


def test_message_requests_require_recipient_control_and_share_only_with_university_peers(client: TestClient) -> None:
    sender_token = register_and_login(client, "sender@ktu.edu.ng", "Sender phone")
    recipient_token = register_and_login(client, "recipient@ktu.edu.ng", "Recipient laptop")
    client.post("/api/v1/profiles", headers=auth_header(sender_token), json={"handle": "sender-peer", "bio": "sender"})
    client.post("/api/v1/profiles", headers=auth_header(recipient_token), json={"handle": "recipient-peer", "bio": "recipient"})

    created = client.post(
        "/api/v1/messages/requests",
        headers=auth_header(sender_token),
        json={"recipient_handle": "recipient-peer", "body": "Would you like to compare notes?"},
    )
    assert created.status_code == 201
    request = created.json()
    assert request["sender_handle"] == "sender-peer"
    assert request["recipient_handle"] == "recipient-peer"
    assert request["status"] == "pending"

    inbox = client.get("/api/v1/messages/requests", headers=auth_header(recipient_token))
    assert inbox.status_code == 200
    assert inbox.json()[0]["id"] == request["id"]

    unauthorized_action = client.patch(
        f"/api/v1/messages/requests/{request['id']}",
        headers=auth_header(sender_token),
        json={"action": "accept"},
    )
    assert unauthorized_action.status_code == 404

    accepted = client.patch(
        f"/api/v1/messages/requests/{request['id']}",
        headers=auth_header(recipient_token),
        json={"action": "accept"},
    )
    assert accepted.status_code == 200
    assert accepted.json()["status"] == "accepted"

    duplicate = client.post(
        "/api/v1/messages/requests",
        headers=auth_header(sender_token),
        json={"recipient_handle": "recipient-peer", "body": "A second note"},
    )
    assert duplicate.status_code == 201
