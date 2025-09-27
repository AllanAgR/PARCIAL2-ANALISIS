"""
CRUD operations for the bakery product management system
"""
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models import Producto
from app.schemas import ProductoCreate, ProductoUpdate
from typing import List, Optional
from fastapi import HTTPException, status


class ProductoCRUD:
    """CRUD operations for Producto model"""

    @staticmethod
    def create_producto(db: Session, producto: ProductoCreate) -> Producto:
        """
        Create a new product in the database
        
        Args:
            db: Database session
            producto: Product data
            
        Returns:
            Created product
            
        Raises:
            HTTPException: If SKU already exists
        """
        try:
            db_producto = Producto(**producto.dict())
            db.add(db_producto)
            db.commit()
            db.refresh(db_producto)
            return db_producto
        except IntegrityError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Product with SKU '{producto.sku}' already exists"
            )

    @staticmethod
    def get_producto(db: Session, producto_id: int) -> Optional[Producto]:
        """
        Get a product by ID
        
        Args:
            db: Database session
            producto_id: Product ID
            
        Returns:
            Product if found, None otherwise
        """
        return db.query(Producto).filter(Producto.id == producto_id).first()

    @staticmethod
    def get_productos(db: Session, skip: int = 0, limit: int = 100) -> List[Producto]:
        """
        Get all products with pagination
        
        Args:
            db: Database session
            skip: Number of records to skip
            limit: Maximum number of records to return
            
        Returns:
            List of products
        """
        return db.query(Producto).offset(skip).limit(limit).all()

    @staticmethod
    def get_producto_by_sku(db: Session, sku: str) -> Optional[Producto]:
        """
        Get a product by SKU
        
        Args:
            db: Database session
            sku: Product SKU
            
        Returns:
            Product if found, None otherwise
        """
        return db.query(Producto).filter(Producto.sku == sku).first()

    @staticmethod
    def update_producto(db: Session, producto_id: int, producto_update: ProductoUpdate) -> Optional[Producto]:
        """
        Update a product
        
        Args:
            db: Database session
            producto_id: Product ID
            producto_update: Updated product data
            
        Returns:
            Updated product if found, None otherwise
            
        Raises:
            HTTPException: If SKU already exists for another product
        """
        db_producto = db.query(Producto).filter(Producto.id == producto_id).first()
        
        if not db_producto:
            return None
            
        try:
            update_data = producto_update.dict(exclude_unset=True)
            
            # Check if SKU is being updated and if it already exists
            if 'sku' in update_data:
                existing_producto = db.query(Producto).filter(
                    Producto.sku == update_data['sku'],
                    Producto.id != producto_id
                ).first()
                if existing_producto:
                    raise HTTPException(
                        status_code=status.HTTP_400_BAD_REQUEST,
                        detail=f"Product with SKU '{update_data['sku']}' already exists"
                    )
            
            for field, value in update_data.items():
                setattr(db_producto, field, value)
            
            db.commit()
            db.refresh(db_producto)
            return db_producto
            
        except HTTPException:
            db.rollback()
            raise
        except IntegrityError:
            db.rollback()
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid data provided"
            )

    @staticmethod
    def delete_producto(db: Session, producto_id: int) -> bool:
        """
        Delete a product
        
        Args:
            db: Database session
            producto_id: Product ID
            
        Returns:
            True if deleted, False if not found
        """
        db_producto = db.query(Producto).filter(Producto.id == producto_id).first()
        
        if not db_producto:
            return False
            
        db.delete(db_producto)
        db.commit()
        return True

    @staticmethod
    def count_productos(db: Session) -> int:
        """
        Count total number of products
        
        Args:
            db: Database session
            
        Returns:
            Total number of products
        """
        return db.query(Producto).count()


# Create CRUD instance
producto_crud = ProductoCRUD()