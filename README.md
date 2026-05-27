# 🚖 TaxiFlow - Sistema de Gestión Operacional de Viajes en Taxi

**Versión**: 0.1.0  
**Estado**: En Desarrollo (25% Implementado)  
**Dataset**: 2021 Yellow Taxi Trip Data

---

## 📋 Descripción del Proyecto

TaxiFlow es un sistema web moderno para gestionar y analizar información operacional de viajes de taxi. Implementa el 25% funcional del sistema basado en 5 casos de uso críticos:

- **CU16**: Iniciar sesión (Autenticación)
- **CU01**: Registrar viaje (CRUD Operativo)
- **CU02**: Consultar viajes (Lectura con relaciones)
- **CU05**: Filtrar viajes (Búsqueda avanzada)
- **CU13**: Generar estadísticas (Análisis y dashboards)

---

## 🛠️ Stack Tecnológico

### Backend
- **FastAPI** 0.109.0 - Framework web asincrónico
- **SQLAlchemy** 2.0.25 - ORM para Python
- **Pydantic** 2.5.2 - Validación de datos

### Base de Datos
- **PostgreSQL** 15 - Base de datos relacional

### Frontend
- **Jinja2** - Motor de templates
- **Bootstrap** 5.3 - Framework CSS
- **Chart.js** 4.4 - Visualización de gráficos

### Autenticación
- **Bcrypt** - Hashing de contraseñas
- **Session-based** - Gestión de sesiones

### Deployment
- **Docker** - Contenedores
- **Docker Compose** - Orquestación local

---

## 🚀 Inicio Rápido

### Requisitos
- Docker y Docker Compose instalados
- O bien: Python 3.11+, PostgreSQL 15+

### Opción 1: Con Docker (Recomendado)

```bash
# Clonar/descargar el proyecto
cd TaxiFlow

# Levantar servicios
docker-compose up -d

# Esperar a que PostgreSQL esté listo (~15 segundos)
docker-compose logs -f db

# La aplicación estará disponible en:
# - API: http://localhost:8000
# - Docs: http://localhost:8000/docs
# - ReDoc: http://localhost:8000/redoc
```

### Opción 2: Sin Docker (Desarrollo Local)

```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno
# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Editar .env con valores locales

# Iniciar servidor
python -m uvicorn app.main:app --reload
```

---

## 👤 Usuarios de Prueba

Todos usan contraseña: `password123`

| Username | Email | Rol | Permisos |
|----------|-------|-----|----------|
| admin | admin@taxiflow.local | ADMIN | Todos |
| operator1 | op1@taxiflow.local | OPERATOR | Ver, crear, editar viajes |
| analyst1 | analyst1@taxiflow.local | ANALYST | Ver viajes, reportes, estadísticas |
| supervisor1 | sup1@taxiflow.local | SUPERVISOR | Supervisión operativa |

---

## 📚 Documentación

### Arquitectura
- `PLAN_IMPLEMENTACION_25_PORCIENTO.md` - Plan maestro
- `ESPECIFICACIONES_TECNICAS_DETALLADAS_PARTE1.md` - Backend detallado
- `ESPECIFICACIONES_TECNICAS_DETALLADAS_PARTE2.md` - Frontend detallado
- `MATRIZ_DE_DECISIONES_Y_ANALISIS_COMPARATIVO.md` - Justificaciones técnicas
- `GUIA_RAPIDA_REFERENCIA.md` - Referencia rápida

---

## 🎯 Casos de Uso Implementados

### CU16 - Iniciar Sesión
**Endpoint**: `POST /api/v1/auth/login`

Autentica usuario con username y contraseña.

```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password123"}'
```

### CU01 - Registrar Viaje
**Endpoint**: `POST /api/v1/trips`

Crea un nuevo registro de viaje.

```bash
curl -X POST http://localhost:8000/api/v1/trips \
  -H "Content-Type: application/json" \
  -d '{
    "vendor_id": 1,
    "pickup_datetime": "2024-01-15T10:30:00",
    "dropoff_datetime": "2024-01-15T11:00:00",
    "passenger_count": 2,
    "trip_distance": 5.5,
    "pickup_location_id": 264,
    "dropoff_location_id": 265,
    "payment_type_id": 1,
    "fare_amount": 15.50,
    "total_amount": 18.50,
    "status_id": 1
  }'
```

### CU02 - Consultar Viajes
**Endpoint**: `GET /api/v1/trips?page=1&page_size=50`

Obtiene viajes paginados.

```bash
curl http://localhost:8000/api/v1/trips?page=1&page_size=10
```

### CU05 - Filtrar Viajes
**Endpoint**: `POST /api/v1/trips/filter/search`

Filtra viajes según criterios.

```bash
curl -X POST http://localhost:8000/api/v1/trips/filter/search \
  -H "Content-Type: application/json" \
  -d '{
    "pickup_location_id": 264,
    "payment_type_id": 1,
    "page": 1,
    "page_size": 50
  }'
```

### CU13 - Generar Estadísticas
**Endpoint**: `GET /api/v1/statistics/trips`

Obtiene estadísticas del sistema.

```bash
curl http://localhost:8000/api/v1/statistics/trips
```

---

## 📁 Estructura del Proyecto

```
TaxiFlow/
├── app/
│   ├── api/v1/
│   │   ├── endpoints/
│   │   │   ├── auth.py          # CU16
│   │   │   ├── trips.py         # CU01, CU02, CU05
│   │   │   └── statistics.py    # CU13
│   │   └── api.py
│   ├── core/
│   │   ├── security.py          # Autenticación
│   │   └── dependencies.py      # Middleware
│   ├── crud/
│   │   ├── user.py
│   │   └── trip.py
│   ├── models/
│   │   ├── user.py, role.py, trip.py, ...
│   │   └── base.py
│   ├── schemas/
│   │   ├── user.py, trip.py, statistics.py
│   │   └── __init__.py
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── filter_service.py
│   │   └── statistics_service.py
│   ├── db/
│   │   ├── session.py
│   │   └── __init__.py
│   ├── main.py
│   ├── settings.py
│   └── __init__.py
│
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── dashboard.html
│   ├── components/
│   │   ├── navbar.html
│   │   ├── sidebar.html
│   │   └── footer.html
│   └── trips/
│       ├── list.html
│       ├── create.html
│       └── filter.html
│
├── static/
│   ├── css/
│   │   ├── main.css
│   │   └── login.css
│   └── js/
│       ├── main.js
│       └── login.js
│
├── sql/
│   ├── init.sql          # Creación de tablas
│   └── seed.sql          # Datos iniciales
│
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── .env
└── README.md
```

---

## 🧪 Testing

```bash
# Ejecutar tests
pytest tests/

# Con coverage
pytest --cov=app tests/
```

---

## 📊 API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🔧 Configuración

### Variables de Entorno (.env)

```
APP_NAME=TaxiFlow
DATABASE_URL=postgresql://admin1:password@localhost:5432/taxiflow
SECRET_KEY=your-super-secret-key
DEBUG=True
HOST=0.0.0.0
PORT=8000
```

---

## 🛑 Troubleshooting

### Error: Port 5432 already in use
```bash
# Cambiar puerto en docker-compose.yml o .env
DATABASE_URL=postgresql://admin1:password@localhost:5433/taxiflow
```

### Error: Database connection refused
```bash
# Esperar a que PostgreSQL esté listo
docker-compose logs db
docker-compose up -d --wait db
```

### Error: Tables not created
```bash
# Ejecutar migrations manualmente
docker exec taxiflow-app python -c "from app.db.session import engine; from app.models.base import Base; Base.metadata.create_all(bind=engine)"
```

---

## 📈 Roadmap

### Fase 2: Gestión de Pagos
- CU06: Registrar pago
- CU07: Validar pago
- CU08: Consultar pagos
- CU09: Consultar ingresos por período

### Fase 3: Reportería Avanzada
- CU10: Generar reportes
- CU11: Analizar zonas
- CU12: Analizar horarios
- CU14: Exportar reportes
- CU15: Dashboard de indicadores

### Fase 4: Administración Completa
- CU17: Gestionar usuarios
- CU18: Gestionar roles/permisos
- CU19: Configurar parámetros

---

## 📞 Soporte

Para reportar bugs o sugerencias, contactar al equipo de desarrollo.

---

## 📄 Licencia

MIT License - 2024

---

**Última actualización**: 26 de mayo de 2026  
**Versión**: 0.1.0

