#!/bin/bash

# Script de inicio rápido para TaxiFlow
# Uso: ./start.sh

echo "🚀 Iniciando TaxiFlow..."

# Verificar si Docker está instalado
if ! command -v docker &> /dev/null; then
    echo "❌ Docker no está instalado. Por favor, instala Docker."
    exit 1
fi

# Verificar si Docker Compose está instalado
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose no está instalado. Por favor, instala Docker Compose."
    exit 1
fi

# Detener contenedores previos (opcional)
echo "🛑 Deteniendo contenedores anteriores (si existen)..."
docker-compose down 2>/dev/null || true

# Construir y levantar servicios
echo "🔨 Construyendo imágenes Docker..."
docker-compose build

echo "📦 Levantando servicios..."
docker-compose up -d

# Esperar a que PostgreSQL esté listo
echo "⏳ Esperando a que PostgreSQL esté listo..."
sleep 5

# Verificar estado
echo "✅ Servicios levantados:"
docker-compose ps

echo ""
echo "================================================"
echo "🎉 TaxiFlow está listo!"
echo "================================================"
echo ""
echo "🌐 Acceso:"
echo "   - API REST:    http://localhost:8000"
echo "   - Swagger:     http://localhost:8000/docs"
echo "   - ReDoc:       http://localhost:8000/redoc"
echo ""
echo "👤 Usuarios de prueba:"
echo "   - admin / password123 (ADMIN)"
echo "   - operator1 / password123 (OPERATOR)"
echo "   - analyst1 / password123 (ANALYST)"
echo ""
echo "📊 Base de datos:"
echo "   - Host:     localhost:5432"
echo "   - Usuario:  admin1"
echo "   - Contraseña: password"
echo "   - BD:       taxiflow"
echo ""
echo "📋 Comandos útiles:"
echo "   - Ver logs:     docker-compose logs -f app"
echo "   - Detener:      docker-compose down"
echo "   - Reiniciar:    docker-compose restart"
echo ""

