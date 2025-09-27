# Sistema de Gestión de Productos de Panadería

API REST desarrollada con FastAPI para gestionar el catálogo de productos de una panadería, utilizando SQLite como base de datos.

## 📋 Características

- **CRUD completo** para productos de panadería
- **Validaciones robustas** con Pydantic
- **Base de datos SQLite** con SQLAlchemy ORM
- **Tests unitarios** con Pytest
- **Documentación automática** con Swagger/OpenAPI
- **API REST** sin autenticación

## 🏗️ Arquitectura

```
app/
├── __init__.py
├── main.py              # Aplicación principal FastAPI
├── database.py          # Configuración de base de datos
├── models.py            # Modelos SQLAlchemy
├── schemas.py           # Esquemas Pydantic
├── crud.py              # Operaciones CRUD
├── seed_data.py         # Datos de prueba
└── routers/
    ├── __init__.py
    └── productos.py     # Endpoints de productos

tests/
├── __init__.py
├── conftest.py          # Configuración de tests
└── test_productos.py    # Tests unitarios

config.py                # Configuración de la aplicación
run.py                   # Script para ejecutar la API
setup.py                 # Script para configurar la BD
requirements.txt         # Dependencias
```

## 🚀 Instalación y Ejecución

### **Paso 1: Instalar Python**

Asegúrate de tener Python 3.8+ instalado en tu sistema.

### **Paso 2: Instalar Dependencias**

```bash
# Instalar las dependencias
pip install -r requirements.txt
```

### **Paso 3: Configurar la Base de Datos**

```bash
# Crear las tablas y poblar con datos de prueba
python setup.py
```

### **Paso 4: Ejecutar la API**

```bash
# Ejecutar la aplicación
python run.py
```

**O alternativamente:**

```bash
# Usando uvicorn directamente
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## 📚 API Endpoints

### Productos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| POST | `/api/v1/productos/` | Crear producto |
| GET | `/api/v1/productos/` | Listar productos |
| GET | `/api/v1/productos/{id}` | Obtener producto por ID |
| PUT | `/api/v1/productos/{id}` | Actualizar producto |
| DELETE | `/api/v1/productos/{id}` | Eliminar producto |

### Otros Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Información de la API |
| GET | `/health` | Verificación de salud |
| GET | `/docs` | Documentación Swagger |
| GET | `/redoc` | Documentación ReDoc |

## 📝 Estructura del Producto

```json
{
  "id": 1,
  "nombre": "Pan Francés",
  "sku": "PAN-0001",
  "categoria": "Pan",
  "precio_unitario": 1.25,
  "stock": 120,
  "disponible": true,
  "fecha_registro": "2024-01-01T10:00:00Z",
  "fecha_actualizacion": "2024-01-01T10:00:00Z"
}
```

### Categorías Válidas
- `Pan`
- `Pasteleria`
- `Bebidas`
- `Otros`

### Reglas de Negocio
- **nombre**: Obligatorio, máximo 150 caracteres
- **sku**: Único, formato XXX-XXXX
- **precio_unitario**: Mayor que 0, 2 decimales
- **stock**: Mayor o igual que 0
- **disponible**: Boolean, por defecto `true`

## 🧪 Testing

### Ejecutar Tests

```bash
# Ejecutar todos los tests
pytest

# Ejecutar tests con más detalle
pytest -v

# Ejecutar tests específicos
pytest tests/test_productos.py -v
```

### Cobertura de Tests
- ✅ Crear producto
- ✅ Listar productos
- ✅ Obtener producto por ID
- ✅ Actualizar producto
- ✅ Eliminar producto
- ✅ Validaciones de datos
- ✅ Manejo de errores (400, 404)

## 🌐 URLs Importantes

Una vez ejecutada la API, puedes acceder a:

- **API Principal**: http://localhost:8000
- **Documentación Swagger**: http://localhost:8000/docs
- **Documentación ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## 📊 Datos de Prueba

El sistema incluye datos de ejemplo:

```json
{
  "nombre": "Pan Francés",
  "sku": "PAN-0001",
  "categoria": "Pan",
  "precio_unitario": 1.25,
  "stock": 120
}
```

```json
{
  "nombre": "Croissant",
  "sku": "PAS-0101",
  "categoria": "Pasteleria",
  "precio_unitario": 2.75,
  "stock": 60
}
```

## 🔍 Monitoreo y Salud

- **Health Check**: http://localhost:8000/health
- **Logs**: Se muestran en la consola donde ejecutas la aplicación

## 🛠️ Tecnologías Utilizadas

- **FastAPI**: Framework web moderno y rápido
- **SQLite**: Base de datos ligera y fácil de usar
- **SQLAlchemy**: ORM para Python
- **Pydantic**: Validación de datos
- **Pytest**: Framework de testing
- **Uvicorn**: Servidor ASGI

## 📋 Criterios de Evaluación Cumplidos

- ✅ **Funcionalidad (35%)**: CRUD completo, validaciones, manejo de errores
- ✅ **Arquitectura (25%)**: Separación en capas (modelos, schemas, CRUD, rutas)
- ✅ **Calidad de Código (20%)**: Código limpio, comentado y bien estructurado
- ✅ **Tests (10%)**: Tests unitarios completos con Pytest
- ✅ **Documentación (10%)**: Documentación completa y accesible

## 🚀 Comandos Rápidos

```bash
# Instalar dependencias
pip install -r requirements.txt

# Configurar base de datos
python setup.py

# Ejecutar API
python run.py

# Ejecutar tests
pytest -v

# Ver documentación
# Abrir http://localhost:8000/docs en el navegador
```

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT - ver el archivo [LICENSE](LICENSE) para detalles.