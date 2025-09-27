"""
Configuration settings for the application
"""
import os
from dotenv import load_dotenv

load_dotenv()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./panaderia.db")

# API configuration
API_TITLE = "Sistema de Gestión de Productos de Panadería"
API_DESCRIPTION = "API REST para gestionar el catálogo de productos de una panadería"
API_VERSION = "1.0.0"
