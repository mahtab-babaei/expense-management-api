from fastapi.testclient import TestClient
from app.main import app
from app.core.database import create_engine, sessionmaker, get_db, Base
from sqlalchemy import StaticPool
import pytest
from faker import Faker
from app.users.models import UserModel
from app.expenses.models import ExpenseModel
from app.auth.jwt_auth import generate_access_token, generate_refresh_token


SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={
                       "check_same_thread": False}, poolclass=StaticPool)

TestSessinLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(scope="package")
def db_session():
    db = TestSessinLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture(scope="module", autouse=True)
def override_dependencies(db_session):
    app.dependency_overrides[get_db] = lambda: db_session
    yield
    app.dependency_overrides.pop(get_db, None)


@pytest.fixture(scope="session", autouse=True)
def tear_up_and_down_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="function")
def anon_client():
    client = TestClient(app)
    yield client


@pytest.fixture(scope="function")
def auth_client(db_session):
    client = TestClient(app)
    user = db_session.query(UserModel).filter_by(username="usertest").one()
    access_token = generate_access_token(user.id)
    refresh_token = generate_refresh_token(user.id)
    client.cookies.set("access_token", access_token)
    client.cookies.set("refresh_token", refresh_token)
    yield client


@pytest.fixture(scope="package", autouse=True)
def generate_mock_data(db_session):
    fake = Faker()

    user = UserModel(username="usertest")
    user.set_password("1234")
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)

    print(f"User created with username: {user.username} and ID: {user.id}")

    expenses_list = []

    for _ in range(10):
        expenses_list.append(
            ExpenseModel(
                user_id=user.id,
                description=fake.sentence(nb_words=6),
                amount=fake.random_int(min=10, max=100)
            )
        )

    db_session.add_all(expenses_list)
    db_session.commit()
    print(f"10 expenses created for user with ID: {user.id}")


@pytest.fixture(scope="function")
def random_expense(db_session):
    user = db_session.query(UserModel).filter_by(username="usertest").one()
    task = db_session.query(ExpenseModel).filter_by(user_id=user.id).first()
    return task
