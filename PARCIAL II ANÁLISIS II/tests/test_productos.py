"""
Unit tests for product endpoints
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy.orm import Session
from app.models import Producto
from app.schemas import CategoriaEnum


class TestProductoEndpoints:
    """Test class for product endpoints"""

    def test_create_producto_success(self, client: TestClient, sample_producto_data):
        """Test successful product creation"""
        response = client.post("/api/v1/productos/", json=sample_producto_data)
        
        assert response.status_code == 201
        data = response.json()
        assert data["nombre"] == sample_producto_data["nombre"]
        assert data["sku"] == sample_producto_data["sku"]
        assert data["categoria"] == sample_producto_data["categoria"]
        assert float(data["precio_unitario"]) == sample_producto_data["precio_unitario"]
        assert data["stock"] == sample_producto_data["stock"]
        assert data["disponible"] == sample_producto_data["disponible"]
        assert "id" in data
        assert "fecha_registro" in data
        assert "fecha_actualizacion" in data

    def test_create_producto_duplicate_sku(self, client: TestClient, sample_producto_data):
        """Test product creation with duplicate SKU"""
        # Create first product
        client.post("/api/v1/productos/", json=sample_producto_data)
        
        # Try to create second product with same SKU
        response = client.post("/api/v1/productos/", json=sample_producto_data)
        
        assert response.status_code == 400
        assert "already exists" in response.json()["detail"]

    def test_create_producto_invalid_data(self, client: TestClient):
        """Test product creation with invalid data"""
        invalid_data = {
            "nombre": "",  # Empty name
            "sku": "PAN-0001",
            "categoria": "Pan",
            "precio_unitario": -1,  # Negative price
            "stock": -5,  # Negative stock
            "disponible": True
        }
        
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422

    def test_get_productos_empty(self, client: TestClient):
        """Test getting products when none exist"""
        response = client.get("/api/v1/productos/")
        
        assert response.status_code == 200
        data = response.json()
        assert data["productos"] == []
        assert data["total"] == 0

    def test_get_productos_with_data(self, client: TestClient, sample_producto_data):
        """Test getting products when data exists"""
        # Create a product
        client.post("/api/v1/productos/", json=sample_producto_data)
        
        response = client.get("/api/v1/productos/")
        
        assert response.status_code == 200
        data = response.json()
        assert len(data["productos"]) == 1
        assert data["total"] == 1
        assert data["productos"][0]["nombre"] == sample_producto_data["nombre"]

    def test_get_producto_by_id_success(self, client: TestClient, sample_producto_data):
        """Test getting a product by ID"""
        # Create a product
        create_response = client.post("/api/v1/productos/", json=sample_producto_data)
        producto_id = create_response.json()["id"]
        
        # Get the product
        response = client.get(f"/api/v1/productos/{producto_id}")
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == producto_id
        assert data["nombre"] == sample_producto_data["nombre"]

    def test_get_producto_by_id_not_found(self, client: TestClient):
        """Test getting a product by non-existent ID"""
        response = client.get("/api/v1/productos/999")
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"]

    def test_update_producto_success(self, client: TestClient, sample_producto_data):
        """Test successful product update"""
        # Create a product
        create_response = client.post("/api/v1/productos/", json=sample_producto_data)
        producto_id = create_response.json()["id"]
        
        # Update the product
        update_data = {
            "nombre": "Updated Pan Francés",
            "precio_unitario": 1.50
        }
        
        response = client.put(f"/api/v1/productos/{producto_id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["nombre"] == update_data["nombre"]
        assert float(data["precio_unitario"]) == update_data["precio_unitario"]
        assert data["id"] == producto_id

    def test_update_producto_not_found(self, client: TestClient):
        """Test updating a non-existent product"""
        update_data = {"nombre": "Updated Product"}
        
        response = client.put("/api/v1/productos/999", json=update_data)
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"]

    def test_delete_producto_success(self, client: TestClient, sample_producto_data):
        """Test successful product deletion"""
        # Create a product
        create_response = client.post("/api/v1/productos/", json=sample_producto_data)
        producto_id = create_response.json()["id"]
        
        # Delete the product
        response = client.delete(f"/api/v1/productos/{producto_id}")
        
        assert response.status_code == 204
        
        # Verify product is deleted
        get_response = client.get(f"/api/v1/productos/{producto_id}")
        assert get_response.status_code == 404

    def test_delete_producto_not_found(self, client: TestClient):
        """Test deleting a non-existent product"""
        response = client.delete("/api/v1/productos/999")
        
        assert response.status_code == 404
        assert "not found" in response.json()["detail"]


class TestProductoValidation:
    """Test class for product validation"""

    def test_price_validation(self, client: TestClient):
        """Test price validation"""
        # Test negative price
        invalid_data = {
            "nombre": "Test Product",
            "sku": "TEST-0001",
            "categoria": "Pan",
            "precio_unitario": -1.0,
            "stock": 10,
            "disponible": True
        }
        
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422

    def test_stock_validation(self, client: TestClient):
        """Test stock validation"""
        # Test negative stock
        invalid_data = {
            "nombre": "Test Product",
            "sku": "TEST-0001",
            "categoria": "Pan",
            "precio_unitario": 1.0,
            "stock": -10,
            "disponible": True
        }
        
        response = client.post("/api/v1/productos/", json=invalid_data)
        assert response.status_code == 422


class TestAPIEndpoints:
    """Test class for general API endpoints"""

    def test_root_endpoint(self, client: TestClient):
        """Test root endpoint"""
        response = client.get("/")
        
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert "docs" in data

    def test_health_check(self, client: TestClient):
        """Test health check endpoint"""
        response = client.get("/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "API is running" in data["message"]