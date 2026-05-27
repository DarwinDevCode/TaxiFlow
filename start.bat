@echo off
REM Script de inicio rápido para TaxiFlow en Windows
REM Uso: start.bat

setlocal enabledelayedexpansion

echo 🚀 Iniciando TaxiFlow...
echo.

REM Verificar si Docker está instalado
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker no está instalado. Por favor, instala Docker Desktop.
    pause
    exit /b 1
)

REM Verificar si Docker Compose está instalado
docker-compose --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker Compose no está instalado. Por favor, instala Docker Desktop.
    pause
    exit /b 1
)

REM Detener contenedores previos (opcional)
echo 🛑 Deteniendo contenedores anteriores (si existen)...
docker-compose down 2>nul

REM Construir y levantar servicios
echo 🔨 Construyendo imágenes Docker...
docker-compose build

echo 📦 Levantando servicios...
docker-compose up -d

REM Esperar a que PostgreSQL esté listo
echo ⏳ Esperando a que PostgreSQL esté listo...
timeout /t 5 /nobreak

REM Verificar estado
echo ✅ Servicios levantados:
docker-compose ps

echo.
echo ================================================
echo 🎉 TaxiFlow está listo!
echo ================================================
echo.
echo 🌐 Acceso:
echo    - API REST:    http://localhost:8000
echo    - Swagger:     http://localhost:8000/docs
echo    - ReDoc:       http://localhost:8000/redoc
echo.
echo 👤 Usuarios de prueba:
echo    - admin / password123 (ADMIN)
echo    - operator1 / password123 (OPERATOR)
echo    - analyst1 / password123 (ANALYST)
echo.
echo 📊 Base de datos:
echo    - Host:     localhost:5432
echo    - Usuario:  admin1
echo    - Contraseña: password
echo    - BD:       taxiflow
echo.
echo 📋 Comandos útiles:
echo    - Ver logs:     docker-compose logs -f app
echo    - Detener:      docker-compose down
echo    - Reiniciar:    docker-compose restart
echo.
pause

