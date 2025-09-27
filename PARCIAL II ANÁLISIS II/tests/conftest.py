"""
Test configuration and fixtures
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db, Base
from app.models import Producto
from app.schemas import CategoriaEnum
from decimal import Decimal

# Test database URL (using SQLite for testing)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database dependency for testing"""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


# Override the dependency
app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="session")
def setup_test_db():
    """Create test database tables"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client(setup_test_db):
    """Create test client"""
    return TestClient(app)


@pytest.fixture
def db_session():
    """Create database session for testing"""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def sample_producto_data():
    """Sample product data for testing"""
    return {
        "nombre": "Pan Francés",
        "sku": "PAN-0001",
        "categoria": "Pan",
        "precio_unitario": 1.25,
        "stock": 120,
        "disponible": True
    }


@pytest.fixture
def sample_producto_2_data():
    """Second sample product data for testing"""
    return {
        "nombre": "Croissant",
        "sku": "PAS-0101",
        "categoria": "Pasteleria",
        "precio_unitario": 2.75,
        "stock": 60,
        "disponible": True
    }


@pytest.fixture
def create_sample_producto(db_session, sample_producto_data):
    """Create a sample product in the database"""
    producto = Producto(**sample_producto_data)
    db_session.add(producto)
    db_session.commit()
    db_session.refresh(producto)
    return producto