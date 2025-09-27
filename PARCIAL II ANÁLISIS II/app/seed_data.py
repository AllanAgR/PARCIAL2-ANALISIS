"""
Script to seed the database with sample data
"""
from sqlalchemy.orm import Session
from app.database import SessionLocal, create_tables
from app.models import Producto
from decimal import Decimal


def seed_database():
    """
    Seed the database with sample products
    """
    # Create tables if they don't exist
    create_tables()
    
    db = SessionLocal()
    
    try:
        # Check if data already exists
        existing_count = db.query(Producto).count()
        if existing_count > 0:
            print(f"Database already contains {existing_count} products. Skipping seed.")
            return
        
        # Sample products data
        sample_products = [
            {
                "nombre": "Pan Francés",
                "sku": "PAN-0001",
                "categoria": "Pan",
                "precio_unitario": Decimal("1.25"),
                "stock": 120,
                "disponible": True
            },
            {
                "nombre": "Croissant",
                "sku": "PAS-0101",
                "categoria": "Pasteleria",
                "precio_unitario": Decimal("2.75"),
                "stock": 60,
                "disponible": True
            },
            {
                "nombre": "Café Americano",
                "sku": "BEB-0201",
                "categoria": "Bebidas",
                "precio_unitario": Decimal("2.50"),
                "stock": 200,
                "disponible": True
            },
            {
                "nombre": "Empanada de Pollo",
                "sku": "EMP-0301",
                "categoria": "Otros",
                "precio_unitario": Decimal("3.00"),
                "stock": 45,
                "disponible": True
            },
            {
                "nombre": "Pan Integral",
                "sku": "PAN-0002",
                "categoria": "Pan",
                "precio_unitario": Decimal("1.50"),
                "stock": 80,
                "disponible": True
            },
            {
                "nombre": "Donut Glaseado",
                "sku": "PAS-0102",
                "categoria": "Pasteleria",
                "precio_unitario": Decimal("2.25"),
                "stock": 30,
                "disponible": True
            }
        ]
        
        # Insert sample products
        for product_data in sample_products:
            producto = Producto(**product_data)
            db.add(producto)
        
        db.commit()
        print(f"Successfully seeded database with {len(sample_products)} products.")
        
    except Exception as e:
        db.rollback()
        print(f"Error seeding database: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()