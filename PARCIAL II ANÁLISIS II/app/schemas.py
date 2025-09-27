"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, Field, validator
from typing import Optional
from decimal import Decimal
from datetime import datetime
from enum import Enum


class CategoriaEnum(str, Enum):
    """Valid categories for products"""
    PAN = "Pan"
    PASTELERIA = "Pasteleria"
    BEBIDAS = "Bebidas"
    OTROS = "Otros"


class ProductoBase(BaseModel):
    """Base schema for product data"""
    nombre: str = Field(..., max_length=150, description="Product name")
    sku: str = Field(..., max_length=20, description="Unique product SKU")
    categoria: CategoriaEnum = Field(..., description="Product category")
    precio_unitario: Decimal = Field(..., gt=0, decimal_places=2, description="Unit price")
    stock: int = Field(..., ge=0, description="Stock quantity")
    disponible: Optional[bool] = Field(default=True, description="Product availability")

    @validator('sku')
    def validate_sku(cls, v):
        """Validate SKU format"""
        if not v or len(v.strip()) == 0:
            raise ValueError('SKU cannot be empty')
        return v.strip().upper()

    @validator('nombre')
    def validate_nombre(cls, v):
        """Validate product name"""
        if not v or len(v.strip()) == 0:
            raise ValueError('Product name cannot be empty')
        return v.strip()


class ProductoCreate(ProductoBase):
    """Schema for creating a new product"""
    pass


class ProductoUpdate(BaseModel):
    """Schema for updating a product"""
    nombre: Optional[str] = Field(None, max_length=150, description="Product name")
    sku: Optional[str] = Field(None, max_length=20, description="Unique product SKU")
    categoria: Optional[CategoriaEnum] = Field(None, description="Product category")
    precio_unitario: Optional[Decimal] = Field(None, gt=0, decimal_places=2, description="Unit price")
    stock: Optional[int] = Field(None, ge=0, description="Stock quantity")
    disponible: Optional[bool] = Field(None, description="Product availability")

    @validator('sku')
    def validate_sku(cls, v):
        """Validate SKU format"""
        if v is not None:
            if not v or len(v.strip()) == 0:
                raise ValueError('SKU cannot be empty')
            return v.strip().upper()
        return v

    @validator('nombre')
    def validate_nombre(cls, v):
        """Validate product name"""
        if v is not None:
            if not v or len(v.strip()) == 0:
                raise ValueError('Product name cannot be empty')
            return v.strip()
        return v


class ProductoResponse(ProductoBase):
    """Schema for product response"""
    id: int
    fecha_registro: datetime
    fecha_actualizacion: datetime

    class Config:
        from_attributes = True


class ProductoListResponse(BaseModel):
    """Schema for product list response"""
    productos: list[ProductoResponse]
    total: int

    class Config:
        from_attributes = True