"""
FastAPI application for Bakery Product Management System
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import productos
from app.database import create_tables
from config import API_TITLE, API_DESCRIPTION, API_VERSION
import uvicorn

# Create FastAPI application
app = FastAPI(
    title=API_TITLE,
    description=API_DESCRIPTION,
    version=API_VERSION,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(productos.router)


@app.on_event("startup")
async def startup_event():
    """Initialize database tables on startup"""
    # Create all tables
    create_tables()


@app.get("/")
async def root():
    """
    Root endpoint - API information
    """
    return {
        "message": "Sistema de Gestión de Productos de Panadería API",
        "version": API_VERSION,
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint
    """
    return {"status": "healthy", "message": "API is running"}


if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )