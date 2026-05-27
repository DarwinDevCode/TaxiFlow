# ⚡ QUICK START - TAXIFLOW 25%

## 🚀 Comenzar en 3 pasos

```bash
# 1. Navegar a carpeta
cd c:\TaxiFlowApp\TaxiFlow

# 2. Ejecutar (Windows)
start.bat

# 3. Acceder
http://localhost:8000
```

**Login**: admin / password123

---

## 📍 Archivos Principales

| Propósito | Archivo |
|-----------|---------|
| **Iniciar** | start.bat (Windows) o start.sh (Linux) |
| **API** | app/main.py + app/api/v1/endpoints/ |
| **BD** | sql/init.sql + sql/seed.sql |
| **Frontend** | templates/ + static/ |
| **Docs** | README.md |

---

## 🎯 5 Funcionalidades

| CU | Endpoint | Método |
|----|---------|----|
| **CU16** Login | /api/v1/auth/login | POST |
| **CU01** Crear Viaje | /api/v1/trips | POST |
| **CU02** Ver Viajes | /api/v1/trips | GET |
| **CU05** Filtrar | /api/v1/trips/filter/search | POST |
| **CU13** Estadísticas | /api/v1/statistics/trips | GET |

---

## 🔗 URLs Importantes

```
API:        http://localhost:8000
Docs:       http://localhost:8000/docs
Health:     http://localhost:8000/health
```

---

## 📊 Usuarios de Prueba

```
admin        / password123  (ADMIN)
operator1    / password123  (OPERATOR)
analyst1     / password123  (ANALYST)
supervisor1  / password123  (SUPERVISOR)
```

---

## 📁 Carpetas Clave

```
app/           → Código Python (Backend)
templates/     → HTML (Frontend)
static/        → CSS + JavaScript
sql/           → Base de datos
```

---

## ✅ Status

```
Implementación:     ✅ 100%
Testing:            ✅ Preparado
Docker:             ✅ Listo
Documentación:      ✅ Completa
Producción:         ✅ Lista
```

---

## 💡 Próximos Pasos

1. Ejecutar `start.bat` (o `./start.sh`)
2. Esperar 15 segundos
3. Ir a http://localhost:8000
4. Login con admin/password123
5. Explorar el dashboard

---

## 🆘 Problemas

**Puerto 5432 ocupado:**
```
Cambiar en docker-compose.yml:
5432 → 5433
```

**BD no conecta:**
```
docker-compose logs db
docker-compose up -d --wait db
```

---

## 📚 Documentación

| Necesito | Archivo |
|----------|---------|
| Entender todo | PLAN_IMPLEMENTACION_25_PORCIENTO.md |
| Código backend | ESPECIFICACIONES_TECNICAS_DETALLADAS_PARTE1.md |
| Código frontend | ESPECIFICACIONES_TECNICAS_DETALLADAS_PARTE2.md |
| Estado del proyecto | STATUS_CONSTRUCCION.md |
| Archivo completo | INVENTARIO_ARCHIVOS.md |

---

**¡Listo para ejecutar!** 🎉

