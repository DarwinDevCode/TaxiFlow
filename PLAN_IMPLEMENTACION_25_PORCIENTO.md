# PLAN DE IMPLEMENTACIÓN DEL 25% - TAXIFLOW
## Análisis Arquitectónico, Selección de CU y Propuesta Técnica

**Fecha**: 26 de mayo de 2026  
**Proyecto**: TaxiFlow - Sistema de Análisis y Gestión Operacional de Viajes en Taxi  
**Alcance**: Implementación del 25% funcional con coherencia técnica y demostración completa

---

## PARTE A: ANÁLISIS ESTRATÉGICO

### A.1 Estructura Actual del Sistema

**Total de Casos de Uso**: 19 CU organizados en 4 paquetes

| Paquete | Cantidad | CU |
|---------|----------|-----|
| Gestión de Viajes | 5 | CU01-CU05 |
| Gestión de Pagos | 4 | CU06-CU09 |
| Reportes y Estadísticas | 6 | CU10-CU15 |
| Administración | 4 | CU16-CU19 |
| **TOTAL** | **19** | - |

**Meta del 25%**: ~4-5 CU implementados

### A.2 Matriz de Criticidad y Dependencias

#### Nivel 1: CRÍTICOS (Debe existir la BD y sistema base)
- **CU16** (Iniciar sesión) - Autenticación
- **CU17** (Gestionar usuarios) - Control de acceso
- **CU18** (Gestionar roles y permisos) - Autorización
- **CU19** (Configurar parámetros del sistema) - Configuración base

#### Nivel 2: NÚCLEO OPERACIONAL (Datos fundamentales)
- **CU01** (Registrar viaje) - Ingesta de datos
- **CU02** (Consultar viajes) - Consulta y visualización
- **CU05** (Filtrar viajes) - Búsqueda avanzada
- **CU06** (Registrar pago) - Datos financieros
- **CU08** (Consultar pagos) - Consulta financiera

#### Nivel 3: NÚCLEO ANALÍTICO (Reportes y estadísticas)
- **CU13** (Generar estadísticas de viajes) - Indicadores
- **CU15** (Visualizar indicadores operativos) - Dashboard

#### Nivel 4: COMPLEMENTARIOS (Validaciones y gestión)
- **CU03** (Gestionar estado operativo del viaje) - Mantenimiento de datos
- **CU04** (Registrar cancelación de viaje) - Casos especiales
- **CU07** (Validar pago) - Integridad financiera
- **CU09** (Consultar ingresos por período) - Análisis financiero
- **CU10** (Generar reportes) - Reportería
- **CU11** (Analizar zonas con mayor demanda) - Análisis geográfico
- **CU12** (Analizar horarios con mayor tráfico) - Análisis temporal
- **CU14** (Exportar reportes) - Integración externa

### A.3 Matriz de Entidades Utilizadas

**Por Paquete:**
- **Viajes**: Tabla `trips` - 9 atributos operacionales
- **Pagos**: Tabla `payments` - 8 atributos financieros
- **Usuarios**: Tabla `users` - Control de acceso
- **Roles/Permisos**: Tablas `roles`, `permissions`, `role_permissions`
- **Zonas**: Tabla `taxi_zones` - Datos geográficos
- **Reportes**: Tabla `reports` - Almacenamiento de reportes
- **Indicadores**: Tabla `operational_indicators` - Métricas

---

## PARTE B: CASOS DE USO SELECCIONADOS PARA EL 25%

### SELECCIÓN FINAL: 5 CASOS DE USO (26% del sistema)

#### **1. CU16 — Iniciar sesión** ⭐⭐⭐ [CRÍTICO]

**Prioridad:** 10 — Operativo  
**Justificación técnica:**
- Funcionalidad **fundamental** para toda la aplicación
- Implementar autenticación JWT/Session desde el inicio
- Permite acceso controlado a todas las demás funcionalidades
- Base para autorización en CU17 y CU18
- Necesario para auditoría y trazabilidad
- Esquema Pydantic simple y validable

**Dependencias cubiertas:**
- Tabla `users`
- Tabla `roles`
- Relación usuario-rol

**Valor aportado:**
- Sistema de autenticación completamente funcional
- Protección de endpoints
- Base para rol-based access control

**Entidades:** users, roles

---

#### **2. CU01 — Registrar viaje** ⭐⭐⭐ [OPERATIVO CRÍTICO]

**Prioridad:** 10 — Operativo  
**Justificación técnica:**
- **Núcleo del sistema** - ingesta de datos
- Demuestra operación CRUD completa
- Valida modelo de datos con Pydantic
- Interactúa con múltiples entidades: `trips`, `vendors`, `taxi_zones`, `payment_types`, `trip_status`
- Permite cargar datos del dataset para pruebas
- Esencial para que existan datos en el sistema

**Dependencias cubiertas:**
- Tabla `trips`
- Tabla `vendors`
- Tabla `taxi_zones`
- Tabla `payment_types`
- Tabla `trip_status`

**Valor aportado:**
- Demostración de integración FastAPI + SQLAlchemy
- Validación de datos con reglas de negocio
- Relaciones entre entidades
- Manejo de transacciones

**Entidades:** trips, vendors, taxi_zones, payment_types, trip_status

---

#### **3. CU02 — Consultar viajes** ⭐⭐⭐ [OPERATIVO CRÍTICO]

**Prioridad:** 9 — Táctico  
**Justificación técnica:**
- Funcionalidad de **lectura e integración de datos**
- Demuestra queries complejas con SQLAlchemy ORM
- Interfaz web con Jinja2 para visualización
- Base para filtrado avanzado (CU05)
- Muestra integración frontend-backend
- Permite validar que CU01 guardó datos correctamente

**Dependencias cubiertas:**
- Consultas sobre tabla `trips`
- Joins con `vendors`, `taxi_zones`, `payment_types`
- Paginación y ordenamiento
- Plantillas Jinja2

**Valor aportado:**
- Dashboard de viajes
- Validación de integridad de datos
- Demostración de rendimiento en consultas
- Experiencia de usuario completa

**Entidades:** trips, vendors, taxi_zones, payment_types

---

#### **4. CU05 — Filtrar viajes** ⭐⭐⭐ [TÁCTICO CRÍTICO]

**Prioridad:** 8 — Táctico  
**Justificación técnica:**
- Demuestra **búsqueda y segmentación avanzada**
- Implementa lógica de filtros dinámicos con SQLAlchemy
- Valida criterios con Pydantic
- Cubre: rangos de fechas, zonas, tipos de tarifa, modalidad de pago, distancias
- Esencial para análisis downstream (reportes, estadísticas)
- Interfaz interactiva con formularios HTML/Bootstrap

**Dependencias cubiertas:**
- Queries parametrizadas
- Filtros dinámicos
- Joins complejos
- Validación de parámetros

**Valor aportado:**
- Capacidad de análisis segmentado
- Base para reportería
- Demostración de arquitectura escalable
- UX profesional con múltiples criterios

**Entidades:** trips, taxi_zones, payment_types

---

#### **5. CU13 — Generar estadísticas de viajes** ⭐⭐⭐ [ANALÍTICO CRÍTICO]

**Prioridad:** 8 — Estratégico  
**Justificación técnica:**
- Demuestra **capacidad analítica** del sistema
- Implementa agregaciones (COUNT, AVG, SUM, GROUP BY)
- Calcula indicadores: promedio distancia, duración, tarifa, viajes por período
- Genera datos para Chart.js (visualización)
- Valida modelo de datos completo
- Separa lógica de negocio en servicios reutilizables

**Dependencias cubiertas:**
- Agregaciones SQL complejas
- Cálculos de business logic
- Series temporales
- Exportación de datos para frontend

**Valor aportado:**
- Demostración de análisis operacional
- Indicadores clave del sistema
- Base para reportería avanzada (CU10)
- Gráficos con Chart.js

**Entidades:** trips, payment_types

---

### Resumen de Cobertura

```
ADMINISTRACIÓN (25% ✓)
├─ CU16: Iniciar sesión ✓ (Autenticación)
└─ Nota: CU17, CU18, CU19 quedan para fase 2

GESTIÓN DE VIAJES (60% ✓)
├─ CU01: Registrar viaje ✓
├─ CU02: Consultar viajes ✓
├─ CU05: Filtrar viajes ✓
└─ Nota: CU03, CU04 quedan para fase 2

REPORTES Y ESTADÍSTICAS (17% ✓)
├─ CU13: Generar estadísticas de viajes ✓
└─ Nota: CU10, CU11, CU12, CU14, CU15 quedan para fase 2

GESTIÓN DE PAGOS (0%)
└─ Nota: CU06-CU09 quedan para fase 2 (serán sencillos una vez base esté lista)
```

**Cobertura total: 5 CU = 26% del sistema (objetivo: 25%)**

---

## PARTE C: FLUJO COMPLETO DEL SISTEMA (25% IMPLEMENTADO)

### Escenario de Demostración

```
1. Usuario accede a login
   └─> CU16: Iniciar sesión
       ├─ Autentica credenciales
       ├─ Genera token JWT o sesión
       └─ Redirige a dashboard

2. Usuario en dashboard accede a "Gestión de Viajes"
   └─> Visualiza listado de viajes (CU02)
       ├─ Consulta todos los viajes registrados
       ├─ Muestra información completa
       └─ Permite navegación y paginación

3. Usuario filtra viajes por criterios específicos
   └─> CU05: Filtrar viajes
       ├─ Aplica filtros: fecha, zona, tipo de pago, etc.
       ├─ Sistema ejecuta queries optimizadas
       └─ Muestra resultados segmentados

4. Usuario registra un nuevo viaje
   └─> CU01: Registrar viaje
       ├─ Completa formulario con datos del viaje
       ├─ Sistema valida con Pydantic
       ├─ Persiste en PostgreSQL
       └─ Confirma registro exitoso

5. Usuario accede a "Reportes y Estadísticas"
   └─> CU13: Generar estadísticas de viajes
       ├─ Sistema calcula indicadores clave
       ├─ Genera gráficos con Chart.js
       ├─ Muestra:
       │  ├─ Total de viajes por período
       │  ├─ Promedio de distancia
       │  ├─ Promedio de tarifa
       │  ├─ Distribución por tipo de pago
       │  └─ Ingresos totales
       └─ Exporta datos para análisis
```

---

## PARTE D: ORDEN DE IMPLEMENTACIÓN TÉCNICO

### Fase 1: Infraestructura Base (Semana 1)

#### 1.1 Configuración del Proyecto
- [x] Crear estructura de carpetas
- [x] Configurar `requirements.txt` con dependencias
- [x] Configurar `settings.py` o `.env` para configuración
- [x] Docker + Docker Compose para PostgreSQL

#### 1.2 Base de Datos
- [x] Ejecutar script SQL en PostgreSQL
- [x] Validar creación de tablas
- [x] Crear datos de seed (usuarios, roles, zonas)
- [x] Crear índices para rendimiento

#### 1.3 Configuración FastAPI
- [ ] Inicializar aplicación FastAPI
- [ ] Configurar conexión SQLAlchemy a PostgreSQL
- [ ] Configurar CORS
- [ ] Crear estructura de enrutamiento

### Fase 2: Modelos y Schemas (Semana 1-2)

#### 2.1 SQLAlchemy ORM Models
- [ ] Modelo `User` (users)
- [ ] Modelo `Role` (roles)
- [ ] Modelo `Permission` (permissions)
- [ ] Modelo `Trip` (trips)
- [ ] Modelo `TaxiZone` (taxi_zones)
- [ ] Modelo `PaymentType` (payment_types)
- [ ] Modelo `TripStatus` (trip_status)
- [ ] Modelo `Vendor` (vendors)

#### 2.2 Pydantic Schemas
- [ ] `UserLogin` - validación de credenciales
- [ ] `TripCreate` - validación de nuevo viaje
- [ ] `TripResponse` - respuesta de viaje
- [ ] `TripFilter` - criterios de filtrado
- [ ] `StatisticsResponse` - respuesta de estadísticas

### Fase 3: CU16 - Autenticación (Semana 2)

#### 3.1 Backend
- [ ] Configurar JWT (python-jose + passlib)
- [ ] Crear función de hash de contraseñas
- [ ] Crear endpoint `POST /api/auth/login`
- [ ] Crear endpoint `POST /api/auth/logout`
- [ ] Crear endpoint `GET /api/auth/me` (usuario actual)
- [ ] Crear middleware de autenticación
- [ ] Crear decorator para proteger rutas

#### 3.2 Frontend
- [ ] Crear `templates/login.html` con Bootstrap
- [ ] Crear formulario de login
- [ ] Crear `static/js/auth.js` para validación
- [ ] Crear `static/css/login.css` personalizado
- [ ] Implementar guardado de token en localStorage

### Fase 4: CU01 - Registrar viaje (Semana 2-3)

#### 4.1 Backend
- [ ] Crear endpoint `POST /api/trips`
- [ ] Validar datos de entrada con Pydantic
- [ ] Validar zonas, tipos de pago, estados
- [ ] Insertar en tabla `trips`
- [ ] Retornar viaje creado
- [ ] Manejar errores de validación

#### 4.2 Frontend
- [ ] Crear `templates/trips/create.html`
- [ ] Crear formulario con todos los campos
- [ ] Implementar validación cliente
- [ ] Integrar con Chart.js para preview (opcional)
- [ ] Implementar feedback de confirmación

### Fase 5: CU02 - Consultar viajes (Semana 3)

#### 5.1 Backend
- [ ] Crear endpoint `GET /api/trips`
- [ ] Implementar paginación (página, tamaño)
- [ ] Implementar ordenamiento (campo, dirección)
- [ ] Crear joins con `vendors`, `taxi_zones`, `payment_types`
- [ ] Optimizar queries con índices
- [ ] Retornar JSON con metadatos de paginación

#### 5.2 Frontend
- [ ] Crear `templates/trips/list.html`
- [ ] Crear tabla responsive con Bootstrap
- [ ] Implementar paginación interactiva
- [ ] Implementar ordenamiento por columnas
- [ ] Crear `static/js/trips-list.js` para AJAX
- [ ] Mostrar detalles al hacer clic

### Fase 6: CU05 - Filtrar viajes (Semana 3-4)

#### 6.1 Backend
- [ ] Extender endpoint `GET /api/trips` con query params
- [ ] Implementar filtros:
  - [ ] Rango de fecha inicial (pickup_datetime_start)
  - [ ] Rango de fecha final (pickup_datetime_end)
  - [ ] Zona de recogida (pickup_location_id)
  - [ ] Zona de destino (dropoff_location_id)
  - [ ] Tipo de tarifa (rate_code)
  - [ ] Modalidad de pago (payment_type_id)
  - [ ] Rango de distancia (trip_distance_min, trip_distance_max)
- [ ] Validar criterios con Pydantic
- [ ] Construir queries dinámicamente con SQLAlchemy

#### 6.2 Frontend
- [ ] Crear `templates/trips/filter.html` o componente
- [ ] Crear formulario con múltiples criterios
- [ ] Implementar selectores de fecha
- [ ] Implementar dropdowns para zonas y tipos
- [ ] Implementar sliders para rango de distancia
- [ ] Crear botón "Aplicar Filtros"
- [ ] Implementar AJAX para búsqueda en vivo
- [ ] Mostrar cantidad de resultados

### Fase 7: CU13 - Generar estadísticas de viajes (Semana 4)

#### 7.1 Backend
- [ ] Crear endpoint `GET /api/statistics/trips`
- [ ] Implementar cálculos:
  - [ ] Total de viajes
  - [ ] Promedio de distancia
  - [ ] Promedio de duración (minutos)
  - [ ] Promedio de tarifa
  - [ ] Total de ingresos
  - [ ] Distribución por tipo de pago (COUNT + GROUP BY)
  - [ ] Viajes por hora del día
  - [ ] Viajes por zona de recogida
  - [ ] Viajes por vendor
- [ ] Permitir filtros de período (fecha inicial/final)
- [ ] Retornar JSON estructurado para Chart.js
- [ ] Optimizar queries para rendimiento

#### 7.2 Frontend
- [ ] Crear `templates/reports/statistics.html`
- [ ] Crear dashboard con Chart.js:
  - [ ] Gráfico de barras: viajes por hora
  - [ ] Gráfico de pie: distribución por tipo de pago
  - [ ] Gráfico de barras: viajes por zona top-10
  - [ ] Gráfico de línea: tendencia temporal
  - [ ] Cards KPI: total viajes, promedio tarifa, total ingresos
- [ ] Implementar filtros de período
- [ ] Crear `static/js/statistics.js` para Chart.js
- [ ] Implementar refresh de datos

### Fase 8: Templates y Layout Base (Continuo)

#### 8.1 Layout Principal
- [ ] Crear `templates/base.html` con navbar
- [ ] Crear navegación principal
- [ ] Crear estructura de sidebars
- [ ] Implementar breadcrumbs
- [ ] Crear footer

#### 8.2 Componentes Reutilizables
- [ ] Crear bloque para alertas/mensajes
- [ ] Crear bloque para modales
- [ ] Crear bloque para formularios
- [ ] Crear bloque para tablas
- [ ] Crear bloque para paginación

### Fase 9: Validaciones y Seguridad (Continuo)

#### 9.1 Backend
- [ ] Implementar validación de entrada con Pydantic
- [ ] Implementar validación de rango de fechas
- [ ] Implementar validación de montos numéricos
- [ ] Implementar CSRF protection
- [ ] Implementar rate limiting
- [ ] Implementar SQL injection prevention

#### 9.2 Frontend
- [ ] Validación cliente con HTML5
- [ ] Validación con JavaScript custom
- [ ] Mensajes de error claros
- [ ] Manejo de timeouts de sesión

### Fase 10: Docker y Despliegue Local (Semana 4-5)

#### 10.1 Dockerfile
- [ ] Crear `Dockerfile` para FastAPI
- [ ] Crear `docker-compose.yml` con FastAPI + PostgreSQL
- [ ] Crear `.dockerignore`
- [ ] Configurar volúmenes para desarrollo

#### 10.2 Despliegue
- [ ] `docker-compose up` para ambiente local
- [ ] Verificar conectividad entre servicios
- [ ] Ejecutar migraciones automáticas
- [ ] Crear script de seed de datos
- [ ] Documentar proceso de levantamiento

### Fase 11: Testing y Documentación (Semana 5)

#### 11.1 Testing
- [ ] Crear tests unitarios para servicios
- [ ] Crear tests de integración para endpoints
- [ ] Crear fixtures de datos de prueba
- [ ] Coverage > 80%

#### 11.2 Documentación
- [ ] Documentar endpoints con OpenAPI/Swagger
- [ ] Crear README con instrucciones de setup
- [ ] Documentar estructura de proyecto
- [ ] Crear guía de contribución

---

## PARTE E: ARQUITECTURA MÍNIMA FUNCIONAL DEL SISTEMA

### E.1 Estructura de Carpetas Recomendada

```
TaxiFlow/
├── app/
│   ├── __init__.py
│   ├── main.py                          # Entrada principal de FastAPI
│   ├── settings.py                      # Configuración centralizada
│   │
│   ├── core/
│   │   ├── __init__.py
│   │   ├── security.py                  # JWT, hash, autenticación
│   │   ├── dependencies.py              # Dependencias compartidas
│   │   └── exceptions.py                # Excepciones personalizadas
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py                      # Base de SQLAlchemy
│   │   ├── session.py                   # Sesión y engine
│   │   └── init_db.py                   # Inicialización de BD
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py                      # Modelo User
│   │   ├── role.py                      # Modelo Role
│   │   ├── permission.py                # Modelo Permission
│   │   ├── trip.py                      # Modelo Trip
│   │   ├── taxi_zone.py                 # Modelo TaxiZone
│   │   ├── payment_type.py              # Modelo PaymentType
│   │   ├── trip_status.py               # Modelo TripStatus
│   │   ├── vendor.py                    # Modelo Vendor
│   │   └── base.py                      # Base declarativa
│   │
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── user.py                      # Schemas de User
│   │   ├── trip.py                      # Schemas de Trip
│   │   ├── statistics.py                # Schemas de Estadísticas
│   │   └── common.py                    # Schemas comunes
│   │
│   ├── crud/
│   │   ├── __init__.py
│   │   ├── user.py                      # CRUD de User
│   │   ├── trip.py                      # CRUD de Trip
│   │   └── base.py                      # Base CRUD genérica
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── auth_service.py              # Lógica de autenticación
│   │   ├── trip_service.py              # Lógica de gestión de viajes
│   │   ├── filter_service.py            # Lógica de filtrado
│   │   ├── statistics_service.py        # Lógica de estadísticas
│   │   └── payment_service.py           # Lógica de pagos (base)
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── api.py                       # Enrutador principal
│   │   └── v1/
│   │       ├── __init__.py
│   │       ├── endpoints/
│   │       │   ├── __init__.py
│   │       │   ├── auth.py              # Rutas de autenticación
│   │       │   ├── trips.py             # Rutas de viajes
│   │       │   ├── statistics.py        # Rutas de estadísticas
│   │       │   └── health.py            # Health check
│   │       └── deps.py                  # Dependencias de API
│   │
│   └── static/
│       ├── css/
│       │   ├── bootstrap.min.css
│       │   ├── main.css
│       │   └── login.css
│       ├── js/
│       │   ├── bootstrap.min.js
│       │   ├── chart.min.js
│       │   ├── auth.js
│       │   ├── trips-list.js
│       │   ├── trips-filter.js
│       │   └── statistics.js
│       └── images/
│           └── logo.png
│
├── templates/
│   ├── base.html                        # Layout base con navbar
│   ├── login.html                       # Página de login
│   │
│   ├── trips/
│   │   ├── list.html                    # Listado de viajes
│   │   ├── create.html                  # Formulario crear viaje
│   │   ├── detail.html                  # Detalle de viaje
│   │   ├── filter.html                  # Filtrado avanzado
│   │   └── components/
│   │       ├── trip_table.html
│   │       └── trip_form.html
│   │
│   ├── reports/
│   │   └── statistics.html              # Dashboard de estadísticas
│   │
│   ├── components/
│   │   ├── navbar.html
│   │   ├── sidebar.html
│   │   ├── footer.html
│   │   ├── alerts.html
│   │   └── pagination.html
│   │
│   └── admin/
│       ├── users.html                   # Gestión de usuarios (base)
│       ├── roles.html                   # Gestión de roles (base)
│       └── config.html                  # Configuración (base)
│
├── tests/
│   ├── __init__.py
│   ├── conftest.py                      # Fixtures pytest
│   ├── test_auth.py
│   ├── test_trips.py
│   ├── test_statistics.py
│   └── integration/
│       └── test_api_flow.py
│
├── docker/
│   ├── Dockerfile
│   ├── docker-compose.yml
│   └── .dockerignore
│
├── sql/
│   ├── init.sql                         # Script de inicialización
│   ├── seed.sql                         # Datos iniciales
│   └── indexes.sql                      # Índices (si es necesario)
│
├── .env.example                         # Variables de entorno ejemplo
├── .env                                 # Variables de entorno (gitignored)
├── requirements.txt                     # Dependencias Python
├── pytest.ini                           # Configuración pytest
├── README.md                            # Documentación
└── .gitignore

```

### E.2 Dependencias Python (`requirements.txt`)

```
# FastAPI y servidor
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-multipart==0.0.6

# Base de datos
sqlalchemy==2.0.25
psycopg2-binary==2.9.9
alembic==1.13.0

# Autenticación y seguridad
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-dotenv==1.0.0

# Validación de datos
pydantic==2.5.2
pydantic-settings==2.1.0

# Utilidades
requests==2.31.0

# Testing
pytest==7.4.3
pytest-asyncio==0.21.1
httpx==0.25.2

# Desarrollo
black==23.12.0
flake8==6.1.0
isort==5.13.2
```

### E.3 Configuración Base (`settings.py`)

```python
from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # App
    APP_NAME: str = "TaxiFlow"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = "postgresql://admin1:password@localhost:5432/taxiflow"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    ALLOWED_ORIGINS: list = ["http://localhost:8000", "http://localhost:3000"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
```

---

## PARTE F: MÓDULOS Y PANTALLAS NECESARIAS

### F.1 Pantallas por Funcionalidad

#### Autenticación (CU16)
```
/login
├─ Formulario de login
├─ Validación cliente
├─ Envío de credenciales
├─ Almacenamiento de token
└─ Redirección a dashboard

/logout
├─ Limpieza de sesión
├─ Redirección a login
└─ Mensaje de despedida
```

#### Gestión de Viajes (CU01, CU02, CU05)
```
/dashboard
├─ Estadísticas rápidas (total viajes, ingresos)
├─ Botón "Registrar viaje"
├─ Botón "Ver viajes"
└─ Botón "Filtrar viajes"

/trips/list
├─ Tabla de viajes
├─ Paginación
├─ Ordenamiento por columnas
├─ Link a detalles
└─ Botón crear nuevo

/trips/create
├─ Formulario completo
├─ Validación cliente
├─ Dropdown de zonas y tipos de pago
├─ Botón enviar
└─ Mensaje de éxito/error

/trips/detail/:id
├─ Información completa del viaje
├─ Información del vendedor
├─ Información del pago
├─ Historial de cambios (opcional)
└─ Botón editar (futuro)

/trips/filter
├─ Formulario de filtros
│  ├─ Date range picker
│  ├─ Dropdown de zonas origen/destino
│  ├─ Dropdown de tipo de tarifa
│  ├─ Dropdown de modalidad de pago
│  ├─ Slider de distancia
│  └─ Botón aplicar filtros
└─ Resultados filtrados
   ├─ Tabla con resultados
   ├─ Cantidad de resultados encontrados
   └─ Opción exportar (futuro)
```

#### Reportes y Estadísticas (CU13)
```
/reports/statistics
├─ Header con período seleccionado
├─ KPIs (tarjetas)
│  ├─ Total de viajes
│  ├─ Promedio de tarifa
│  ├─ Total de ingresos
│  └─ Promedio de distancia
├─ Gráficos
│  ├─ Gráfico de línea: viajes por hora
│  ├─ Gráfico de pie: distribución por pago
│  ├─ Gráfico de barras: zonas top-10
│  └─ Gráfico de barras: viajes por vendor
├─ Tabla de resumen
└─ Botón descargar (futuro)
```

### F.2 Componentes Reutilizables

| Componente | Ubicación | Uso |
|-----------|-----------|-----|
| Navbar | templates/components/navbar.html | Todas las páginas |
| Sidebar | templates/components/sidebar.html | Todas menos login |
| Footer | templates/components/footer.html | Todas las páginas |
| Alerts | templates/components/alerts.html | Mensajes de éxito/error |
| Pagination | templates/components/pagination.html | Listados |
| Form Fields | templates/components/form_fields.html | Formularios |
| Modal | templates/components/modal.html | Confirmaciones |

---

## PARTE G: ENTIDADES Y TABLAS INVOLUCRADAS

### G.1 Tablas Utilizadas en el 25%

#### Tabla: `users`
```sql
-- Funcionalidad: CU16 (Autenticación)
-- Campos: user_id, username, email, password_hash, role_id, user_status, 
--         last_login, created_at
```

#### Tabla: `roles`
```sql
-- Funcionalidad: CU16 (Asociación con usuario)
-- Campos: role_id, role_name, description
```

#### Tabla: `trips`
```sql
-- Funcionalidad: CU01, CU02, CU05 (Registro, consulta, filtrado)
-- Campos: trip_id, vendor_id, pickup_datetime, dropoff_datetime, 
--         passenger_count, trip_distance, pickup_location_id, 
--         dropoff_location_id, rate_code, payment_type_id, fare_amount,
--         extra_amount, mta_tax, tip_amount, tolls_amount, 
--         improvement_surcharge, congestion_surcharge, total_amount, 
--         status_id, created_at
```

#### Tabla: `taxi_zones`
```sql
-- Funcionalidad: CU02, CU05 (Información geográfica de viajes)
-- Campos: zone_id, borough, zone_name, service_zone
```

#### Tabla: `payment_types`
```sql
-- Funcionalidad: CU01, CU02, CU05, CU13 (Tipo de pago)
-- Campos: payment_type_id, payment_type_name, description
```

#### Tabla: `trip_status`
```sql
-- Funcionalidad: CU01 (Estado del viaje)
-- Campos: status_id, status_name, description
```

#### Tabla: `vendors`
```sql
-- Funcionalidad: CU02 (Información del vendedor)
-- Campos: vendor_id, vendor_name, description
```

### G.2 Relaciones de Entidades

```
users
  └─ role_id ──────────── roles

trips
  ├─ vendor_id ────────── vendors
  ├─ pickup_location_id ─ taxi_zones
  ├─ dropoff_location_id ─ taxi_zones
  ├─ payment_type_id ──── payment_types
  └─ status_id ────────── trip_status
```

### G.3 Índices Críticos para Rendimiento

```sql
-- Para CU02 (Consultar viajes)
CREATE INDEX idx_trips_pickup_datetime ON trips(pickup_datetime);
CREATE INDEX idx_trips_dropoff_datetime ON trips(dropoff_datetime);
CREATE INDEX idx_trips_pickup_location ON trips(pickup_location_id);
CREATE INDEX idx_trips_dropoff_location ON trips(dropoff_location_id);

-- Para CU05 (Filtrar viajes)
CREATE INDEX idx_trips_vendor ON trips(vendor_id);
CREATE INDEX idx_trips_payment_type ON trips(payment_type_id);

-- Para CU13 (Estadísticas)
CREATE INDEX idx_trips_status ON trips(status_id);
```

---

## PARTE H: RIESGOS TÉCNICOS Y RECOMENDACIONES

### H.1 Riesgos Identificados

#### 🔴 ALTO RIESGO: Autenticación incompleta

**Descripción:** Si CU16 no se implementa correctamente, todos los endpoints quedan expuestos.

**Impacto:** Seguridad crítica comprometida.

**Recomendación:**
- Implementar JWT desde el inicio
- Crear middleware centralizado de validación
- Usar `Depends` de FastAPI para inyectar usuario autenticado
- Testear todos los endpoints con y sin autenticación

**Mitigación:**
```python
# Usar dependencia centralizada
from fastapi import Depends, HTTPException

async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    # Validar token y retornar usuario
    ...
```

---

#### 🔴 ALTO RIESGO: Validación de datos incompleta (CU01)

**Descripción:** Si CU01 no valida correctamente, datos corruptos llenan la BD.

**Impacto:** Integridad de datos comprometida, análisis incorrectos downstream (CU13).

**Recomendación:**
- Validar con Pydantic en todas las capas
- Validar reglas de negocio (fecha inicio < fecha fin, distancia > 0)
- Usar constraints en BD como backup
- Ejecutar tests de validación exhaustivos

**Validaciones críticas:**
```python
class TripCreate(BaseModel):
    pickup_datetime: datetime
    dropoff_datetime: datetime
    trip_distance: Decimal
    fare_amount: Decimal
    
    @field_validator('dropoff_datetime')
    def validate_dropoff_after_pickup(cls, v, info):
        if info.data.get('pickup_datetime') and v <= info.data['pickup_datetime']:
            raise ValueError('Dropoff debe ser después de pickup')
        return v
    
    @field_validator('trip_distance')
    def validate_positive_distance(cls, v):
        if v <= 0:
            raise ValueError('Distancia debe ser positiva')
        return v
```

---

#### 🟡 MEDIO RIESGO: Rendimiento de queries en CU02 y CU05

**Descripción:** Sin índices y queries optimizadas, tablas con millones de registros será lenta.

**Impacto:** UX pobre, timeouts, mala experiencia.

**Recomendación:**
- Usar índices en campos de filtrado
- Implementar paginación obligatoria (no traer todos los registros)
- Usar LIMIT/OFFSET en queries
- Usar select() selective para no traer columnas innecesarias
- Cachear datos de referencia (zonas, tipos de pago)

**Query optimizada:**
```python
# ❌ LENTA - trae todos los registros
trips = db.query(Trip).all()

# ✅ RÁPIDA - con paginación e índices
trips = db.query(Trip)\
    .filter(Trip.pickup_datetime >= start_date)\
    .options(selectinload(Trip.zone))\
    .limit(50)\
    .offset((page-1)*50)\
    .all()
```

---

#### 🟡 MEDIO RIESGO: Cálculos de estadísticas (CU13) sin caché

**Descripción:** Recalcular estadísticas cada vez es costoso con muchos datos.

**Impacto:** Lentitud en dashboard, carga del servidor.

**Recomendación:**
- Implementar caché con Redis (opcional para MVP)
- Pre-calcular estadísticas al actualizar datos
- Usar agregaciones SQL eficientes
- Limitar período de análisis

**Agregación optimizada:**
```python
stats = db.query(
    func.count(Trip.trip_id).label('total_trips'),
    func.avg(Trip.trip_distance).label('avg_distance'),
    func.sum(Trip.total_amount).label('total_revenue')
).filter(Trip.pickup_datetime.between(start, end)).one()
```

---

#### 🟡 MEDIO RIESGO: Salto de CU de Pagos (CU06-CU09)

**Descripción:** Se omiten CU06-CU09 (Gestión de Pagos) en el 25%.

**Impacto:** Reportes de ingresos incompletos en fase 2.

**Recomendación:**
- Implementar tabla `payments` como complemento de `trips` en fase 2
- Por ahora, leer datos de pago directamente de `trips`
- Diseñar schema de `payments` ahora (tabla ya existe en BD)
- Preparar servicios de pago para reutilizar

**Estrategia:**
```python
# En CU13, leer datos de pago de trips (fase 1)
stats = db.query(Trip).filter(...).group_by(Trip.payment_type_id)

# En fase 2, migrar a tabla payments
stats = db.query(Payment).filter(...).group_by(Payment.payment_type_id)
```

---

#### 🟡 MEDIO RIESGO: Ausencia de CU de Administración (CU17-CU19)

**Descripción:** CU16 autentifica pero CU17/CU18/CU19 no se implementan en fase 1.

**Impacto:** No hay gestión de usuarios ni permisos granulares en fase 1.

**Recomendación:**
- Implementar 1 rol fijo en fase 1 (admin, operator, analyst)
- Crear seed de usuarios en script `seed.sql`
- Preparar estructura de permisos ahora
- Implementar RBAC básico en fase 1
- CU17/CU18/CU19 quedan para fase 2

**Usuarios de seed:**
```sql
INSERT INTO roles (role_name, description) VALUES
    ('ADMIN', 'Administrador'),
    ('OPERATOR', 'Operador de despacho'),
    ('ANALYST', 'Analista de datos');

INSERT INTO users (username, email, password_hash, role_id, user_status) VALUES
    ('admin', 'admin@taxiflow.local', '...hash...', 1, 'ACTIVE'),
    ('operator1', 'op1@taxiflow.local', '...hash...', 2, 'ACTIVE'),
    ('analyst1', 'analyst1@taxiflow.local', '...hash...', 3, 'ACTIVE');
```

---

#### 🟢 BAJO RIESGO: Falta de Chart.js en CU13

**Descripción:** Chart.js es opcional pero importante para demostración.

**Impacto:** Dashboard menos impactante visualmente.

**Recomendación:**
- Implementar Chart.js desde el inicio
- Incluir en `requirements.txt` o CDN
- Usar templates reutilizables para gráficos
- Mockear datos si BD no tiene suficientes registros

**Template base para gráficos:**
```html
<canvas id="chart-viajes-por-hora"></canvas>
<script>
    const ctx = document.getElementById('chart-viajes-por-hora').getContext('2d');
    new Chart(ctx, {
        type: 'line',
        data: {{ chart_data | safe }},
        options: { responsive: true }
    });
</script>
```

---

### H.2 Checklist de Mitigación

- [ ] **JWT**: Implementar desde el inicio, testear en todos los endpoints
- [ ] **Validación**: Usar Pydantic en todas las capas, tests exhaustivos
- [ ] **Índices**: Crear índices en campos críticos antes de queries
- [ ] **Paginación**: Obligatoria en todos los listados
- [ ] **Error handling**: Excepciones claras con mensajes amigables
- [ ] **Logging**: Registrar operaciones críticas para debugging
- [ ] **Caché**: Preparar estructura para Redis en futuro
- [ ] **Testing**: Tests unitarios y de integración desde inicio
- [ ] **Documentación**: Documentar API con OpenAPI/Swagger

---

### H.3 Decisiones Arquitectónicas Críticas

#### ✅ Usar Session-based Auth O JWT?

**Decisión:** JWT para APIs modernas y escalables.

**Razón:**
- Mejor para arquitecturas sin estado
- Compatible con frontend y mobile futuro
- Token auto-validable sin consultar BD

**Implementación:**
```python
from fastapi_jwt_extended import JWTManager, create_access_token

jwt = JWTManager(app)

@app.post("/api/auth/login")
def login(credentials: LoginSchema):
    user = verify_user(credentials)
    token = create_access_token(identity=user.user_id)
    return {"access_token": token}
```

---

#### ✅ SQLAlchemy ORM O SQL Raw?

**Decisión:** SQLAlchemy ORM para mantenibilidad.

**Razón:**
- Evita SQL injection
- Relaciones automáticas
- Queries reutilizables
- Migraciones con Alembic

**Implementación:**
```python
# ✅ Usar ORM
trips = db.query(Trip).filter_by(status_id=1).all()

# ❌ Evitar raw SQL
trips = db.execute("SELECT * FROM trips WHERE status_id = 1").all()
```

---

#### ✅ Jinja2 O SPA (React/Vue)?

**Decisión:** Jinja2 para MVP simple, escalable después.

**Razón:**
- Menos complejidad inicialmente
- Compatibilidad con FastAPI nativa
- Suficiente para demostración
- Fácil migrar a frontend SPA si es necesario

---

#### ✅ PostgreSQL indices?

**Decisión:** Crear índices ahora, no "premature optimization".

**Razón:**
- Dataset es grande (millones de registros)
- Campos de filtrado son predecibles
- Impacto de índices es significativo
- Costo bajo de mantenimiento

---

## PARTE I: CONCLUSIONES Y RECOMENDACIÓN FINAL

### Resumen Ejecutivo

**Para implementar el 25% de TaxiFlow de manera coherente, funcional y demostrable, se recomienda:**

#### 5 Casos de Uso Seleccionados:
1. **CU16** — Iniciar sesión (Autenticación JWT)
2. **CU01** — Registrar viaje (CRUD operativo)
3. **CU02** — Consultar viajes (Lectura y visualización)
4. **CU05** — Filtrar viajes (Búsqueda avanzada)
5. **CU13** — Generar estadísticas de viajes (Análisis y dashboards)

#### Stack Tecnológico:
- **Backend**: FastAPI + SQLAlchemy
- **Frontend**: Jinja2 + Bootstrap + Chart.js
- **BD**: PostgreSQL
- **Autenticación**: JWT
- **Validación**: Pydantic
- **Deployment**: Docker + Docker Compose

#### Timeline Estimado:
- **Semana 1**: Infraestructura + Modelos + CU16
- **Semana 2**: CU01 + CU02
- **Semana 3**: CU05 + Refinamientos
- **Semana 4**: CU13 + Testing
- **Semana 5**: Documentación + Deployment

#### Valor Demostrable:
✅ Flujo completo: Login → Registrar viaje → Consultar → Filtrar → Analizar  
✅ Integridad de datos garantizada  
✅ Experiencia de usuario completa  
✅ Base sólida para futuras fases  
✅ Documentación clara para evaluadores  

---

### Ventajas de Esta Selección

| Ventaja | Detalle |
|---------|---------|
| **Coberencia** | Los 5 CU se integran naturalmente en un flujo |
| **Completitud** | Toca autenticación, operaciones, análisis |
| **Viabilidad** | Realista para ambiente académico |
| **Demostrabilidad** | Funcionalidad visible y testeable |
| **Escalabilidad** | Base sólida para futuras fases |
| **Testabilidad** | Componentes unitarios y de integración |

---

### Próximas Fases (Futuro)

**Fase 2 (Gestión de Pagos):**
- CU06, CU07, CU08, CU09

**Fase 3 (Reportería Avanzada):**
- CU10, CU11, CU12, CU14, CU15

**Fase 4 (Administración Completa):**
- CU17, CU18, CU19

---

**Este documento constituye la base arquitectónica y funcional para la implementación del 25% de TaxiFlow.**

**Recomendación: Proceder con implementación siguiendo orden especificado en Parte D.**


