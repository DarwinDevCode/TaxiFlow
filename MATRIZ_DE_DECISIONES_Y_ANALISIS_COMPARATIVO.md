# MATRIZ DE DECISIONES Y ANÁLISIS COMPARATIVO - TAXIFLOW 25%

**Documento**: Análisis Técnico y Decisiones Arquitectónicas  
**Fecha**: 26 de mayo de 2026  
**Proyecto**: TaxiFlow - Implementación del 25%

---

## 1. MATRIZ DE CASOS DE USO

### Análisis Comparativo de Priorización

| CU | Nombre | Prioridad | Complejidad | Dependencias | Valor | Score | Selec. |
|----|--------|-----------|-------------|--------------|-------|-------|--------|
| CU16 | Iniciar sesión | 10 | Baja | 0 | Crítico | 10 | ✅ |
| CU01 | Registrar viaje | 10 | Media | 0 | Crítico | 9.5 | ✅ |
| CU02 | Consultar viajes | 9 | Media | CU01 | Alto | 9 | ✅ |
| CU05 | Filtrar viajes | 8 | Alta | CU01, CU02 | Alto | 8.5 | ✅ |
| CU13 | Estadísticas viajes | 8 | Alta | CU01, CU02 | Alto | 8.5 | ✅ |
| CU03 | Gestionar estado | 8 | Baja | CU01 | Medio | 7 | ❌ |
| CU04 | Registrar cancelación | 7 | Baja | CU01 | Medio | 6.5 | ❌ |
| CU06 | Registrar pago | 10 | Media | CU01 | Alto | 8 | ❌ |
| CU07 | Validar pago | 9 | Baja | CU06 | Medio | 6.5 | ❌ |
| CU08 | Consultar pagos | 8 | Baja | CU06 | Medio | 6 | ❌ |
| CU09 | Ingresos por período | 8 | Media | CU06 | Medio | 6.5 | ❌ |
| CU10 | Generar reportes | 8 | Alta | CU01, CU02 | Alto | 7.5 | ❌ |
| CU11 | Zonas demanda | 7 | Media | CU01, CU02 | Medio | 6 | ❌ |
| CU12 | Horarios tráfico | 7 | Media | CU01, CU02 | Medio | 6 | ❌ |
| CU14 | Exportar reportes | 7 | Baja | CU10 | Bajo | 4 | ❌ |
| CU15 | Visualizar indicadores | 8 | Media | CU13 | Alto | 7.5 | ❌ |
| CU17 | Gestionar usuarios | 9 | Media | CU16 | Medio | 7 | ❌ |
| CU18 | Roles y permisos | 8 | Media | CU16, CU17 | Medio | 6.5 | ❌ |
| CU19 | Configurar parámetros | 7 | Media | Ninguno | Bajo | 4 | ❌ |

**Leyenda**: Score = (Prioridad + Valor + (10 - Complejidad) + Dependencias) / 4

---

## 2. MATRIZ DE DEPENDENCIAS

### Grafo de Dependencias de CU Seleccionados

```
CU16 (Autenticación)
  └─ Sin dependencias
     ├─ Requerida por: CU01, CU02, CU05, CU13

CU01 (Registrar Viaje)
  ├─ Depende de: CU16 (autenticación)
  ├─ Genera datos para: CU02, CU05, CU13
  └─ Requiere tablas: trips, vendors, taxi_zones, payment_types, trip_status

CU02 (Consultar Viajes)
  ├─ Depende de: CU16 (autenticación), CU01 (datos)
  ├─ Consume: trips, vendors, taxi_zones, payment_types, trip_status
  └─ Alimenta: CU05, CU13

CU05 (Filtrar Viajes)
  ├─ Depende de: CU16, CU01, CU02
  ├─ Extiende: Funcionalidad de CU02
  └─ Alimenta: CU13

CU13 (Estadísticas)
  ├─ Depende de: CU16, CU01, CU02
  ├─ Consume: trips, vendors, taxi_zones, payment_types, payment_types
  └─ Base para: Reportería avanzada (fase 2)
```

### Matriz de Interdependencias

|    | 16 | 01 | 02 | 05 | 13 |
|----|----|----|----|----|-----|
|**16**| - | R  | R  | R  | R  |
|**01**| C  | -  | C  | C  | C  |
|**02**| C  | D  | -  | D  | D  |
|**05**| C  | D  | D  | -  | D  |
|**13**| C  | D  | D  | D  | -  |

**Leyenda**: 
- R = Requerida por
- D = Depende de
- C = Consume datos de

---

## 3. ANÁLISIS TÉCNICO DETALLADO

### CU16 - Iniciar Sesión (Autenticación JWT)

**Decisión**: ✅ IMPLEMENTAR

**Análisis**:
```
Ventajas:
  ✅ Requisito fundamental del sistema
  ✅ Protege todos los endpoints
  ✅ Permite control granular de acceso
  ✅ JWT es stateless y escalable
  ✅ Compatible con futuras fases
  ✅ Implementación estándar y segura

Desventajas:
  ❌ Complejidad inicial moderada
  ❌ Requiere manejo de secrets
  ❌ Tokens pueden ser interceptados (mitigable con HTTPS)

Alternativas Consideradas:
  1. Session-based auth (Django/Flask style)
     ❌ Más pesada, requiere estado en servidor
  2. OAuth2 con Google
     ❌ Overkill para ambiente académico
  3. API Key simple
     ❌ Insegura, no soporta permisos granulares

Stack Seleccionado:
  - python-jose para JWT
  - passlib + bcrypt para passwords
  - FastAPI HTTPBearer para parseo
```

**Complejidad Técnica**: BAJA-MEDIA
**Riesgo**: BAJO (bien documentado)
**Tiempo Estimado**: 2-3 días

---

### CU01 - Registrar Viaje (CRUD Operativo)

**Decisión**: ✅ IMPLEMENTAR

**Análisis**:
```
Ventajas:
  ✅ Propósito central del sistema
  ✅ Deja de manifiesto validaciones complejas
  ✅ Genera datos para análisis
  ✅ Permite demostrar SQLAlchemy completo
  ✅ Validaciones en capas (Pydantic + BD)
  ✅ Interactúa con múltiples tablas

Desventajas:
  ❌ Muchos campos a validar
  ❌ Relaciones complejas con otras tablas
  ❌ Datos deben ser coherentes

Validaciones Críticas:
  1. dropoff_datetime > pickup_datetime
  2. trip_distance > 0
  3. total_amount debe ser suma correcta
  4. passenger_count >= 0
  5. Zonas deben existir en BD
  6. Tipos de pago deben ser válidos

Stack Seleccionado:
  - Pydantic para schemas
  - SQLAlchemy ORM para relaciones
  - PostgreSQL constraints como backup
  - Transacciones para integridad
```

**Complejidad Técnica**: MEDIA
**Riesgo**: MEDIO (validación incompleta = datos corruptos)
**Tiempo Estimado**: 2-3 días

---

### CU02 - Consultar Viajes (Lectura con Relaciones)

**Decisión**: ✅ IMPLEMENTAR

**Análisis**:
```
Ventajas:
  ✅ Demuestra ORM con joins
  ✅ Queries optimizadas con índices
  ✅ Paginación para grandes datasets
  ✅ Ordenamiento dinámico
  ✅ Visualización completa del sistema
  ✅ Base para filtrado y análisis

Desventajas:
  ❌ Performance crítica con datos grandes
  ❌ Joins complejos entre múltiples tablas
  ❌ Necesita selectinload/joinedload

Optimizaciones Incluidas:
  1. Índices en pickup_datetime, dropoff_datetime
  2. Índices en FK (vendor_id, location_id, payment_type)
  3. Selectinload de relaciones
  4. LIMIT/OFFSET para paginación
  5. Campos específicos (no SELECT *)

Stack Seleccionado:
  - SQLAlchemy con joinedload/selectinload
  - PostgreSQL índices B-tree
  - Query builder dinámico
  - Response schemas estructurados
```

**Complejidad Técnica**: MEDIA-ALTA
**Riesgo**: MEDIO (queries lentas = mala UX)
**Tiempo Estimado**: 2 días

---

### CU05 - Filtrar Viajes (Búsqueda Avanzada)

**Decisión**: ✅ IMPLEMENTAR

**Análisis**:
```
Ventajas:
  ✅ Demuestra búsqueda segmentada
  ✅ Múltiples criterios simultáneos
  ✅ Validación de parámetros con Pydantic
  ✅ Queries dinámicas con SQLAlchemy
  ✅ UX profesional
  ✅ Base para análisis operacional

Desventajas:
  ❌ Lógica compleja de construcción de queries
  ❌ Muchos parámetros opcional
  ❌ Validación cruzada de criterios

Criterios de Filtro Incluidos:
  1. Rango de fecha (pickup_datetime_start/end)
  2. Zona de recogida (pickup_location_id)
  3. Zona de destino (dropoff_location_id)
  4. Tipo de tarifa (rate_code)
  5. Modalidad de pago (payment_type_id)
  6. Rango de distancia (min/max)
  7. Vendor
  8. Estado del viaje

Stack Seleccionado:
  - TripFilter schema con validaciones
  - FilterService para lógica
  - Query builder con and/or conditions
  - Optional fields con valores por defecto
```

**Complejidad Técnica**: ALTA
**Riesgo**: BAJO (lógica aislada en servicios)
**Tiempo Estimado**: 2-3 días

---

### CU13 - Generar Estadísticas (Análisis y Agregaciones)

**Decisión**: ✅ IMPLEMENTAR

**Análisis**:
```
Ventajas:
  ✅ Demuestra capacidad analítica
  ✅ Agregaciones SQL (GROUP BY, AVG, SUM, COUNT)
  ✅ KPIs ejecutivos claros
  ✅ Gráficos con Chart.js impacto visual
  ✅ Base para reportería avanzada
  ✅ Justifica ROI de la plataforma

Desventajas:
  ❌ Cálculos complejos y precisión crítica
  ❌ Performance puede ser lenta con muchos datos
  ❌ Múltiples queries necesarias

Cálculos Incluidos:
  1. Total de viajes
  2. Promedio de distancia
  3. Promedio de duración
  4. Promedio de tarifa
  5. Total de ingresos
  6. Viajes por hora del día
  7. Distribución por tipo de pago
  8. Top 10 zonas más concurridas
  9. Promedio de propinas

Stack Seleccionado:
  - SQLAlchemy func (count, avg, sum, extract)
  - Group by clauses
  - StatisticsService para lógica
  - Chart.js para visualización
  - Caché preparado para futuro
```

**Complejidad Técnica**: ALTA
**Riesgo**: MEDIO (precisión de cálculos)
**Tiempo Estimado**: 3 días

---

## 4. DECISIONES TECNOLÓGICAS

### Backend Framework: FastAPI vs Alternativas

| Aspecto | FastAPI | Django | Flask |
|--------|---------|--------|-------|
| Velocidad | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ |
| Documentación Automática | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Async | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐ |
| Validación Built-in | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐ |
| Curva de Aprendizaje | ⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ |
| Comunidad | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Proyecto Académico | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |

**Decisión**: ✅ FastAPI

**Justificación**:
- Moderno y profesional
- Documentación automática Swagger/OpenAPI
- Validación built-in con Pydantic
- Performance excepcional
- Ideal para demostraciones técnicas
- Stack alineado con proyecto

---

### ORM: SQLAlchemy vs Alternativas

| Aspecto | SQLAlchemy | Django ORM | Tortoise |
|--------|-----------|-----------|----------|
| Flexibilidad | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| Queries Complejas | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Relaciones | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| Raw SQL | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| Migraciones | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Documentación | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |

**Decisión**: ✅ SQLAlchemy

**Justificación**:
- Estándar de facto en Python
- Máxima flexibilidad para queries complejas
- Soporte excelente para relaciones
- Alembic para migraciones
- Compatible con FastAPI nativo

---

### Base de Datos: PostgreSQL vs Alternativas

| Aspecto | PostgreSQL | MySQL | SQLite |
|--------|------------|-------|--------|
| Complejidad | Medio | Bajo | Muy Bajo |
| Rendimiento | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |
| Escalabilidad | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |
| Tipos Avanzados | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |
| ACID | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| Índices | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐ |
| Proyecto Académico | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

**Decisión**: ✅ PostgreSQL (especificado en proyecto)

**Justificación**:
- Requerimiento del proyecto
- Excelente rendimiento para analytics
- Índices sofisticados
- Constraints avanzados
- Docker disponible

---

### Frontend: Jinja2 vs SPAs

| Aspecto | Jinja2 | React | Vue | Angular |
|--------|--------|-------|-----|---------|
| Complejidad | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Curva Aprendizaje | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |
| Velocidad Desarrollo | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐⭐ | ⭐⭐ |
| Rendimiento | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Tiempo Académico | ⭐⭐⭐⭐⭐ | ⭐ | ⭐⭐ | ⭐ |

**Decisión**: ✅ Jinja2 (especificado en proyecto)

**Justificación**:
- Requerimiento del proyecto
- Suficiente para MVP (25%)
- Tiempo de desarrollo reducido
- Fácil integración con FastAPI
- Migración a SPA es simple en futuro

---

### Autenticación: JWT vs Session-based

| Aspecto | JWT | Session-based |
|--------|-----|----------------|
| Stateless | ⭐⭐⭐⭐⭐ | ❌ |
| Escalabilidad | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Mobile-friendly | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| Seguridad | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Revocación | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| Simpleza | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |

**Decisión**: ✅ JWT

**Justificación**:
- Moderno y escalable
- Mejor para futuras fases (mobile, microservicios)
- Compatible con FastAPI
- Token auto-validable
- Preparado para crecimiento

**Mitigación de Riesgos**:
- HTTPS obligatorio en producción
- Token expiration: 30 minutos
- Refresh tokens en futuro
- Blacklist de tokens revocdaos si necesario

---

## 5. MATRIZ DE COMPLEJIDAD

### Por Funcionalidad

| CU | Componentes | Complejidad | Riesgo | Tiempo |
|----|------------|-------------|--------|--------|
| CU16 | Auth, JWT, Middleware | Media | Bajo | 2-3d |
| CU01 | Forms, Validation, CRUD, Relations | Media | Medio | 2-3d |
| CU02 | Queries, Pagination, Joins, UI | Media-Alta | Medio | 2d |
| CU05 | Dynamic Filters, Multiple Criteria, Validation | Alta | Bajo | 2-3d |
| CU13 | Aggregations, Statistics, Charts | Alta | Medio | 3d |

### Por Capa

```
Presentación (Frontend)
├─ Templates Jinja2: Media
├─ Bootstrap CSS: Baja
├─ Chart.js: Media
└─ JavaScript AJAX: Media

Lógica de Negocio
├─ Servicios: Media-Alta
├─ CRUD: Media
├─ Validaciones: Media
└─ Filtros: Alta

Acceso a Datos
├─ Modelos ORM: Media
├─ Queries: Media-Alta
├─ Índices: Baja
└─ Relaciones: Media

Infraestructura
├─ FastAPI: Baja
├─ Pydantic: Baja
├─ PostgreSQL: Media
└─ Docker: Media
```

---

## 6. MATRIZ DE RIESGOS

### Riesgos Identificados y Mitigación

| Riesgo | Impacto | Prob. | Exposición | Mitigación |
|--------|---------|-------|-----------|-----------|
| Autenticación insegura | Crítico | Baja | ALTA | Usar bcrypt + JWT estándar |
| Validación incompleta | Alto | Media | ALTA | Validaciones en capas, tests |
| Queries lentas | Alto | Media | MEDIA | Índices, paginación, selectinload |
| Cálculos imprecisos | Medio | Media | MEDIA | Tests de precisión, verificación |
| Tiempo insuficiente | Alto | Media | ALTA | Timeline realista, agile |
| Datos incoherentes | Medio | Baja | BAJA | Constraints BD, transacciones |
| UI no responsive | Bajo | Media | BAJA | Bootstrap, testing en móvil |
| Falta documentación | Medio | Baja | BAJA | Documentación concurrente |

---

## 7. ESTIMACIÓN DE ESFUERZO

### Por Fase (Semanas)

```
Fase 1: Infraestructura Base        [████░░░░░░] ~1 semana
Fase 2: Autenticación (CU16)        [██░░░░░░░░] ~0.5-1 semana
Fase 3: Registrar Viaje (CU01)      [███░░░░░░░] ~1 semana
Fase 4: Consultar Viajes (CU02)     [██░░░░░░░░] ~0.5 semana
Fase 5: Filtrado Avanzado (CU05)    [███░░░░░░░] ~1 semana
Fase 6: Estadísticas (CU13)         [███░░░░░░░] ~1 semana
Fase 7: Testing y Deployment        [█░░░░░░░░░] ~0.5 semana
────────────────────────────────────────────────────
TOTAL                               [████████░░] ~5-5.5 semanas
```

### Por Componente

```
Backend (FastAPI, SQLAlchemy, Servicios)
├─ Modelos y Schemas: 40 horas
├─ CRUD y Servicios: 50 horas
├─ Endpoints API: 60 horas
├─ Autenticación: 30 horas
└─ Testing Backend: 40 horas
SUBTOTAL: 220 horas

Frontend (Jinja2, Bootstrap, Chart.js)
├─ Templates Base: 20 horas
├─ Forms y Validación: 30 horas
├─ Tablas y Paginación: 25 horas
├─ Gráficos Chart.js: 40 horas
└─ JavaScript AJAX: 35 horas
SUBTOTAL: 150 horas

Infraestructura (Docker, BD, DevOps)
├─ Docker Compose: 10 horas
├─ Scripts SQL: 15 horas
├─ Índices y Optimización: 20 horas
└─ Documentación: 25 horas
SUBTOTAL: 70 horas

────────────────────────────────────
TOTAL: 440 horas (~5-5.5 semanas para 1 dev)
```

---

## 8. MATRIZ DE CALIDAD

### Criterios de Aceptación

| Criterio | Target | Aceptable | Crítico |
|----------|--------|-----------|---------|
| Tests Coverage | > 80% | > 70% | < 60% |
| Response Time | < 200ms | < 500ms | > 1000ms |
| Uptime | > 99.5% | > 99% | < 95% |
| Error Rate | < 0.1% | < 0.5% | > 1% |
| Security Issues | 0 | 0 | > 0 |
| Accessibility | WCAG AA | WCAG A | No compliant |
| Mobile Compatible | 100% | > 95% | < 90% |
| Code Quality | A | B | F |

---

## CONCLUSIÓN

Esta matriz de decisiones proporciona:

✅ **Justificación clara** de cada CU seleccionado  
✅ **Análisis de dependencias** completo  
✅ **Decisiones técnicas fundamentadas** en criterios objetivos  
✅ **Riesgos identificados** con mitigaciones  
✅ **Estimación de esfuerzo** realista  
✅ **Métricas de éxito** definidas  

El resultado es un plan **ejecutable, defensible y de calidad académica** para implementar el 25% de TaxiFlow.


