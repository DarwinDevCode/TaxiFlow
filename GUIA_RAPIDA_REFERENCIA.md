# 🚀 GUÍA RÁPIDA DE REFERENCIA - TAXIFLOW 25%

**Uso**: Referencia rápida durante la implementación  
**Actualizar**: Según progreso del proyecto

---

## 📍 UBICACIÓN DE ARCHIVOS

Todos los archivos están en: **C:\TaxiFlowApp\TaxiFlow\**

```
PLAN_IMPLEMENTACION_25_PORCIENTO.md               ← Plan maestro
ESPECIFICACIONES_TECNICAS_DETALLADAS_PARTE1.md   ← Backend (Python)
ESPECIFICACIONES_TECNICAS_DETALLADAS_PARTE2.md   ← Frontend (HTML/CSS/JS)
RESUMEN_EJECUTIVO_Y_CHECKLIST.md                 ← Checklist de seguimiento
MATRIZ_DE_DECISIONES_Y_ANALISIS_COMPARATIVO.md   ← Justificaciones técnicas
INDICE_DE_DOCUMENTOS.md                          ← Navegación
```

---

## 🎯 LOS 5 CASOS DE USO

```
CU16: Iniciar sesión (Autenticación)
CU01: Registrar viaje (CRUD)
CU02: Consultar viajes (Lectura)
CU05: Filtrar viajes (Búsqueda avanzada)
CU13: Estadísticas (Análisis)
```

---

## 📊 TABLAS PRINCIPALES

```sql
users              ← Autenticación (CU16)
roles              ← Roles y autorización
permissions        ← Permisos
trips              ← Viajes (CU01, CU02, CU05, CU13)
taxi_zones         ← Zonas geográficas
payment_types      ← Tipos de pago
trip_status        ← Estados del viaje
vendors            ← Proveedores de datos
```

---

## 🛠️ STACK

```
Backend:      FastAPI
ORM:          SQLAlchemy
BD:           PostgreSQL
Frontend:     Jinja2 + Bootstrap
Auth:         JWT + Bcrypt
Charts:       Chart.js
Testing:      Pytest
Deployment:   Docker Compose
```

---

## 📁 ESTRUCTURA CARPETAS (A CREAR)

```
app/
├── api/v1/endpoints/
│   ├── auth.py        (CU16)
│   ├── trips.py       (CU01, CU02, CU05)
│   └── statistics.py  (CU13)
├── core/
│   ├── security.py
│   └── dependencies.py
├── crud/
│   ├── user.py
│   └── trip.py
├── models/
│   ├── user.py
│   ├── trip.py
│   ├── ...
├── schemas/
│   ├── user.py
│   ├── trip.py
│   └── statistics.py
├── services/
│   ├── auth_service.py
│   ├── filter_service.py
│   └── statistics_service.py
├── db/
│   ├── session.py
│   └── base.py
└── main.py

templates/
├── login.html
├── dashboard.html
├── trips/
│   ├── list.html
│   ├── create.html
│   ├── filter.html
│   └── detail.html
├── reports/
│   └── statistics.html
└── components/
    ├── navbar.html
    ├── sidebar.html
    └── ...

static/
├── css/
│   ├── main.css
│   └── login.css
└── js/
    ├── auth.js
    ├── dashboard.js
    └── statistics.js
```

---

## ✅ CHECKLIST RÁPIDO POR FASE

### Fase 1: Infraestructura (3 días)
- [ ] Estructura de carpetas
- [ ] Docker + Docker Compose
- [ ] PostgreSQL + Tablas
- [ ] Datos de seed (usuarios, zonas, etc.)
- [ ] Modelos SQLAlchemy básicos

### Fase 2: Autenticación (2-3 días)
- [ ] JWT + Bcrypt configurados
- [ ] Endpoints login/logout
- [ ] Middleware de autenticación
- [ ] Template login.html
- [ ] Tests de autenticación

### Fase 3: Registrar Viaje (2-3 días)
- [ ] CRUD operativo
- [ ] Validaciones Pydantic
- [ ] Endpoint POST /api/v1/trips
- [ ] Template formulario
- [ ] Tests de validación

### Fase 4: Consultar Viajes (2 días)
- [ ] Queries con joins
- [ ] Endpoint GET /api/v1/trips con paginación
- [ ] Template tabla
- [ ] Tests de rendimiento

### Fase 5: Filtrado (2-3 días)
- [ ] TripFilter schema
- [ ] FilterService
- [ ] Query builder dinámico
- [ ] Template filtros
- [ ] Tests de combinaciones

### Fase 6: Estadísticas (3 días)
- [ ] StatisticsService
- [ ] Agregaciones SQL
- [ ] Endpoint GET /api/v1/statistics/trips
- [ ] Gráficos Chart.js
- [ ] Tests de precisión

### Fase 7: Refinamientos (2-3 días)
- [ ] UI/UX consistente
- [ ] Documentación Swagger
- [ ] README
- [ ] Code cleanup

### Fase 8: Testing y Deployment (2-3 días)
- [ ] Tests > 80% coverage
- [ ] Docker local funcionando
- [ ] README con instrucciones

---

## 🔐 USUARIOS DE PRUEBA (CREAR EN SEED)

```sql
admin / admin123          (ADMIN)
operator1 / operator123   (OPERATOR)
analyst1 / analyst123     (ANALYST)
supervisor1 / sup123      (SUPERVISOR)
```

---

## 📍 ENDPOINTS FastAPI

```
POST   /api/v1/auth/login              (CU16)
GET    /api/v1/auth/me                 (CU16)
POST   /api/v1/auth/logout             (CU16)

POST   /api/v1/trips                   (CU01)
GET    /api/v1/trips                   (CU02)
GET    /api/v1/trips/{trip_id}         (CU02)
POST   /api/v1/trips/filter            (CU05)

GET    /api/v1/statistics/trips        (CU13)
```

---

## 🎨 PANTALLAS A CREAR

```
/login                                 (CU16)
/dashboard                             (CU13)
/trips/create                          (CU01)
/trips/list                            (CU02)
/trips/filter                          (CU05)
/reports/statistics                    (CU13)
```

---

## 📊 VALIDACIONES CRÍTICAS

### CU01 (Registrar Viaje)
- [ ] dropoff_datetime > pickup_datetime
- [ ] trip_distance > 0
- [ ] passenger_count >= 0
- [ ] total_amount >= 0
- [ ] total_amount = sum(fare + extra + tax + tips + surcharges)
- [ ] Zonas existen en BD
- [ ] Tipos de pago válidos

### CU05 (Filtrar)
- [ ] Fechas coherentes (start <= end)
- [ ] Distancia coherente (min <= max)
- [ ] Parámetros opcionales

### CU13 (Estadísticas)
- [ ] Cálculos precisos
- [ ] Períodos válidos

---

## ⚠️ RIESGOS PRINCIPALES

```
🔴 CRÍTICO: Autenticación insegura
   → Usar bcrypt + JWT HS256

🟡 ALTO: Validación incompleta
   → Validar en Pydantic + BD constraints

🟡 ALTO: Queries lentas
   → Crear índices + paginación obligatoria

🟡 MEDIO: Cálculos imprecisos
   → Tests de precisión en CU13
```

---

## 🚀 DEPLOYMENT LOCAL

```bash
# Estructura
docker-compose up -d

# Acceso
API:      http://localhost:8000
Docs:     http://localhost:8000/docs
Redoc:    http://localhost:8000/redoc
BD:       localhost:5432
```

---

## 📈 TIMELINE REALISTA

| Semana | Fases | CU | Horas |
|--------|-------|----|----|
| 1 | 1-2 | CU16 | 80 |
| 2 | 3-4 | CU01, CU02 | 80 |
| 3 | 5-6 | CU05, CU13 | 100 |
| 4-5 | 7-8 | Refinamientos, Testing | 180 |
| **TOTAL** | | **440 horas** | |

---

## 🎯 DEMOSTRACIÓN

Flujo de demostración:
```
Login (CU16)
  ↓ [admin / admin123]
Dashboard (CU13 - KPIs iniciales)
  ↓ [Registrar viaje]
Crear Viaje (CU01)
  ↓ [Formulario + submit]
Ver Viajes (CU02 - Tabla)
  ↓ [Ver listado]
Filtrar (CU05 - Búsqueda avanzada)
  ↓ [Aplicar criterios]
Estadísticas (CU13 - Gráficos)
  ↓ [Visualizar análisis]
```

Tiempo de demostración: ~10 minutos

---

## 📚 DOCUMENTOS POR NECESIDAD

| Si necesitas... | Ve a... |
|---|---|
| Entender todo | PLAN_IMPLEMENTACION_25_PORCIENTO.md |
| Código backend | ESPECIFICACIONES_TECNICAS_DETALLADAS_PARTE1.md |
| Código frontend | ESPECIFICACIONES_TECNICAS_DETALLADAS_PARTE2.md |
| Checklist | RESUMEN_EJECUTIVO_Y_CHECKLIST.md |
| Justificar decisiones | MATRIZ_DE_DECISIONES_Y_ANALISIS_COMPARATIVO.md |
| Navegar | INDICE_DE_DOCUMENTOS.md |

---

## 💡 TIPS DE IMPLEMENTACIÓN

1. **Modelos primero**: Crea todos los modelos SQLAlchemy antes de endpoints
2. **Tests concurrentes**: Escribe tests mientras implementas
3. **Índices desde el inicio**: Crea índices críticos en Fase 1
4. **AJAX para UI**: Usa fetch para actualización dinámica
5. **Validaciones en capas**: Pydantic + BD constraints + lógica
6. **Servicios reutilizables**: Centraliza lógica en servicios
7. **Templates base**: Crea base.html primero para reutilizar

---

## 🔍 BÚSQUEDA RÁPIDA

| Tema | Líneas de código | Ubicación |
|------|-----------------|-----------|
| Modelo Trip | ~50 | Parte 1 - Sección 3.5 |
| Endpoint login | ~20 | Parte 1 - Sección 9.1 |
| Endpoint trips | ~50 | Parte 1 - Sección 9.2 |
| Template login | ~50 | Parte 2 - Sección 11.2 |
| Template lista | ~100 | Parte 2 - Sección 11.4 |
| Gráficos Chart.js | ~100 | Parte 2 - Sección 12.5 |
| Docker Compose | ~30 | Parte 2 - Sección 13.2 |

---

## 🎓 PARA PRESENTACIÓN EN CLASE

**Slide 1**: Introducción TaxiFlow
- Mostrar: RESUMEN_ENTREGA_FINAL.md página 1

**Slide 2-3**: Por qué estos 5 CU
- Mostrar: PLAN_IMPLEMENTACION_25_PORCIENTO.md - Sección A

**Slide 4**: Stack tecnológico
- Mostrar: MATRIZ_DE_DECISIONES - Sección 4

**Slide 5**: Arquitectura
- Mostrar: PLAN_IMPLEMENTACION_25_PORCIENTO.md - Sección C

**Slide 6**: Timeline
- Mostrar: RESUMEN_EJECUTIVO_Y_CHECKLIST.md - Timeline

**Slide 7**: Demostración en vivo
- Demostrar: Flujo completo del sistema

---

## 🏁 CHECKLIST PRE-DEFENSA

- [ ] He leído PLAN_IMPLEMENTACION_25_PORCIENTO.md
- [ ] Entiendo por qué seleccionar estos 5 CU
- [ ] Puedo defender cada decisión técnica
- [ ] El sistema está funcionando 100%
- [ ] Tengo datos de prueba listos
- [ ] He practicado el flujo de demostración
- [ ] Puedo responder preguntas técnicas
- [ ] Documentación está completa

---

## 📞 ÚLTIMA REFERENCIA

Si no encuentras algo:
1. Busca en INDICE_DE_DOCUMENTOS.md
2. Luego en PLAN_IMPLEMENTACION_25_PORCIENTO.md
3. Luego en documento específico (Parte 1 o Parte 2)
4. Luego en MATRIZ_DE_DECISIONES

---

**Última actualización**: 26 de mayo de 2026  
**Versión**: 1.0

¡Éxito con TaxiFlow! 🚀

