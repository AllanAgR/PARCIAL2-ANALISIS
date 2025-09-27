"""
API routes for product management
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.schemas import ProductoCreate, ProductoUpdate, ProductoResponse, ProductoListResponse
from app.crud import producto_crud

router = APIRouter(prefix="/api/v1/productos", tags=["productos"])


@router.post("/", response_model=ProductoResponse, status_code=status.HTTP_201_CREATED)
def create_producto(
    producto: ProductoCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new product
    
    - **nombre**: Product name (max 150 characters)
    - **sku**: Unique product SKU (format: XXX-XXXX)
    - **categoria**: Product category (Pan, Pasteleria, Bebidas, Otros)
    - **precio_unitario**: Unit price (must be > 0)
    - **stock**: Stock quantity (must be >= 0)
    - **disponible**: Product availability (default: true)
    """
    return producto_crud.create_producto(db=db, producto=producto)


@router.get("/", response_model=ProductoListResponse)
def get_productos(
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return"),
    db: Session = Depends(get_db)
):
    """
    Get all products with pagination
    
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100, max: 1000)
    """
    productos = producto_crud.get_productos(db=db, skip=skip, limit=limit)
    total = producto_crud.count_productos(db=db)
    
    return ProductoListResponse(productos=productos, total=total)


@router.get("/{producto_id}", response_model=ProductoResponse)
def get_producto(
    producto_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a product by ID
    
    - **producto_id**: Product ID
    """
    producto = producto_crud.get_producto(db=db, producto_id=producto_id)
    
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {producto_id} not found"
        )
    
    return producto


@router.put("/{producto_id}", response_model=ProductoResponse)
def update_producto(
    producto_id: int,
    producto_update: ProductoUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a product by ID
    
    - **producto_id**: Product ID
    - **producto_update**: Updated product data (all fields optional)
    """
    producto = producto_crud.update_producto(
        db=db, 
        producto_id=producto_id, 
        producto_update=producto_update
    )
    
    if not producto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {producto_id} not found"
        )
    
    return producto


@router.delete("/{producto_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_producto(
    producto_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a product by ID
    
    - **producto_id**: Product ID
    """
    deleted = producto_crud.delete_producto(db=db, producto_id=producto_id)
    
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Product with ID {producto_id} not found"
        )