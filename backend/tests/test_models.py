from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.db import Base
from app.models import Alias, PrivateIdentity, PublicProfile, University, User, VerificationRecord


def test_identity_foundation_keeps_private_and_public_data_separate() -> None:
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        university = University(name="Kampuzen Test University", slug="ktu")
        user = User(university=university, email="student@example.edu")
        private = PrivateIdentity(user=user, legal_name="Test Student", matriculation_reference="KTU-001")
        profile = PublicProfile(user=user, visibility_mode="pseudonymous")
        alias = Alias(profile=profile, handle="campus-learner")
        record = VerificationRecord(user=user, method="manual_review")
        session.add_all([university, user, private, profile, alias, record])
        session.commit()

        saved_user = session.scalar(select(User).where(User.email == "student@example.edu"))
        assert saved_user is not None
        assert saved_user.university.slug == "ktu"
        assert saved_user.private_identity.legal_name == "Test Student"
        assert saved_user.public_profile.alias.handle == "campus-learner"
        assert saved_user.verification_records[0].status == "pending"


def test_alias_handles_are_unique() -> None:
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        university = University(name="Kampuzen Test University", slug="ktu")
        first = User(university=university, email="one@example.edu", public_profile=PublicProfile(alias=Alias(handle="same-handle")))
        second = User(university=university, email="two@example.edu", public_profile=PublicProfile(alias=Alias(handle="same-handle")))
        session.add_all([university, first, second])
        try:
            session.commit()
        except Exception:
            session.rollback()
            assert True
        else:
            raise AssertionError("duplicate aliases must be rejected")
