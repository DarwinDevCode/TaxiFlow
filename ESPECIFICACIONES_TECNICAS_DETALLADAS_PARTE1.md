# ESPECIFICACIONES TÉCNICAS DETALLADAS - TAXIFLOW 25%
## Guía de Implementación Paso a Paso

---

## 1. CONFIGURACIÓN INICIAL DEL PROYECTO

### 1.1 Estructura de Carpetas Inicial

```bash
mkdir -p TaxiFlow/{app,templates,static,tests,docker,sql}
cd TaxiFlow

# Subcarpetas de app
mkdir -p app/{core,db,models,schemas,crud,services,api/v1/endpoints}

# Subcarpetas de templates y static
mkdir -p templates/{trips,reports,components,admin}
mkdir -p static/{css,js,images}

# Subcarpetas de sql
mkdir -p sql
```

### 1.2 Archivo `.env`

```env
# Application
APP_NAME=TaxiFlow
APP_VERSION=0.1.0
DEBUG=True

# Database
DATABASE_URL=postgresql://admin1:password@localhost:5432/taxiflow
SQLALCHEMY_ECHO=True

# Security
SECRET_KEY=your-super-secret-key-change-in-production-12345
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Server
HOST=0.0.0.0
PORT=8000
```

### 1.3 requirements.txt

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
pyjwt==2.8.0

# Validación de datos
pydantic==2.5.2
pydantic-settings==2.1.0

# Utilidades
requests==2.31.0
python-dateutil==2.8.2

# Testing
pytest==7.4.3
pytest-asyncio==0.21.1
httpx==0.25.2

# Desarrollo
black==23.12.0
flake8==6.1.0
isort==5.13.2
```

---

## 2. CONFIGURACIÓN DE LA BASE DE DATOS

### 2.1 Script de Inicialización SQL

**Archivo:** `sql/init.sql`

```sql
-- Script SQL ya proporcionado (console_1.sql adjunto)
-- Este script crea todas las tablas necesarias
-- Ejecutar en PostgreSQL antes de iniciar la aplicación
```

### 2.2 Script de Datos de Seed

**Archivo:** `sql/seed.sql`

```sql
-- Limpiar datos existentes
DELETE FROM roles CASCADE;
DELETE FROM permissions CASCADE;
DELETE FROM users CASCADE;
DELETE FROM vendors CASCADE;
DELETE FROM taxi_zones CASCADE;
DELETE FROM trip_status CASCADE;
DELETE FROM payment_types CASCADE;

-- Insertar roles
INSERT INTO roles (role_name, description) VALUES
    ('ADMIN', 'Administrador del sistema'),
    ('OPERATOR', 'Operador de despacho'),
    ('ANALYST', 'Analista de datos'),
    ('SUPERVISOR', 'Supervisor de operaciones');

-- Insertar usuarios de prueba
-- Contraseña: admin123 (hasheada con bcrypt)
INSERT INTO users (username, email, password_hash, role_id, user_status) VALUES
    ('admin', 'admin@taxiflow.local', '$2b$12$KIX...', 1, 'ACTIVE'),
    ('operator1', 'op1@taxiflow.local', '$2b$12$KIX...', 2, 'ACTIVE'),
    ('analyst1', 'analyst1@taxiflow.local', '$2b$12$KIX...', 3, 'ACTIVE'),
    ('supervisor1', 'sup1@taxiflow.local', '$2b$12$KIX...', 4, 'ACTIVE');

-- Insertar vendors
INSERT INTO vendors (vendor_id, vendor_name, description) VALUES
    (1, 'Creative Mobile Technologies', 'Vendor oficial NYC'),
    (2, 'VeriFone Transportation Solutions', 'Vendor oficial NYC');

-- Insertar estados de viaje
INSERT INTO trip_status (status_name, description) VALUES
    ('COMPLETED', 'Viaje completado'),
    ('CANCELLED', 'Viaje cancelado'),
    ('IN_PROGRESS', 'Viaje en progreso'),
    ('PENDING_REVIEW', 'Pendiente de revisión');

-- Insertar tipos de pago
INSERT INTO payment_types (payment_type_name, description) VALUES
    (1, 'Credit card', 'Pago con tarjeta de crédito'),
    (2, 'Cash', 'Pago en efectivo'),
    (3, 'No charge', 'Sin costo'),
    (4, 'Dispute', 'En disputa'),
    (5, 'Unknown', 'Desconocido'),
    (6, 'Voided trip', 'Viaje cancelado');

-- Insertar taxi zones (ejemplo para NYC)
-- Los datos completos deben venir del dataset
INSERT INTO taxi_zones (zone_id, borough, zone_name, service_zone) VALUES
    (1, 'Manhattan', 'Newark Airport', 'EWR'),
    (2, 'Manhattan', 'Manhattan', 'Manhattan'),
    (3, 'Queens', 'Queens', 'Queens'),
    (4, 'Brooklyn', 'Brooklyn', 'Brooklyn'),
    (5, 'Bronx', 'Bronx', 'Bronx'),
    (264, 'Manhattan', 'Upper West Side South', 'Manhattan'),
    (265, 'Manhattan', 'Upper West Side North', 'Manhattan');

-- Insertar permisos
INSERT INTO permissions (permission_name, description) VALUES
    ('VIEW_TRIPS', 'Ver viajes'),
    ('CREATE_TRIP', 'Crear viaje'),
    ('EDIT_TRIP', 'Editar viaje'),
    ('DELETE_TRIP', 'Eliminar viaje'),
    ('VIEW_REPORTS', 'Ver reportes'),
    ('GENERATE_REPORTS', 'Generar reportes'),
    ('VIEW_STATISTICS', 'Ver estadísticas'),
    ('VIEW_PAYMENTS', 'Ver pagos'),
    ('MANAGE_USERS', 'Gestionar usuarios'),
    ('MANAGE_ROLES', 'Gestionar roles');

-- Asignar permisos a roles (ejemplo)
-- ADMIN: todos los permisos
INSERT INTO role_permissions (role_id, permission_id) 
    SELECT 1, permission_id FROM permissions;

-- OPERATOR: crear y ver viajes
INSERT INTO role_permissions (role_id, permission_id)
    SELECT 2, permission_id FROM permissions 
    WHERE permission_name IN ('VIEW_TRIPS', 'CREATE_TRIP', 'EDIT_TRIP');

-- ANALYST: ver reportes y estadísticas
INSERT INTO role_permissions (role_id, permission_id)
    SELECT 3, permission_id FROM permissions 
    WHERE permission_name IN ('VIEW_TRIPS', 'VIEW_REPORTS', 'VIEW_STATISTICS');

-- SUPERVISOR: supervisar operaciones
INSERT INTO role_permissions (role_id, permission_id)
    SELECT 4, permission_id FROM permissions 
    WHERE permission_name IN ('VIEW_TRIPS', 'VIEW_REPORTS', 'VIEW_STATISTICS', 'VIEW_PAYMENTS');
```

---

## 3. MODELOS SQLAlchemy

### 3.1 Base declarativa

**Archivo:** `app/models/base.py`

```python
from sqlalchemy.orm import declarative_base

Base = declarative_base()
```

### 3.2 Modelo User

**Archivo:** `app/models/user.py`

```python
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import Base

class User(Base):
    __tablename__ = "users"
    
    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(120), unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    role_id = Column(Integer, ForeignKey("roles.role_id"), nullable=False)
    user_status = Column(String(20), default="ACTIVE")
    last_login = Column(DateTime)
    failed_attempts = Column(Integer, default=0)
    session_status = Column(String(20), default="OFFLINE")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    role = relationship("Role", back_populates="users")
    
    def __repr__(self):
        return f"<User {self.username}>"
```

### 3.3 Modelo Role

**Archivo:** `app/models/role.py`

```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class Role(Base):
    __tablename__ = "roles"
    
    role_id = Column(Integer, primary_key=True, index=True)
    role_name = Column(String(50), unique=True, nullable=False)
    description = Column(String)
    
    # Relaciones
    users = relationship("User", back_populates="role")
    permissions = relationship(
        "Permission",
        secondary="role_permissions",
        back_populates="roles"
    )
    
    def __repr__(self):
        return f"<Role {self.role_name}>"
```

### 3.4 Modelo Permission

**Archivo:** `app/models/permission.py`

```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class Permission(Base):
    __tablename__ = "permissions"
    
    permission_id = Column(Integer, primary_key=True, index=True)
    permission_name = Column(String(100), unique=True, nullable=False)
    description = Column(String)
    
    # Relaciones
    roles = relationship(
        "Role",
        secondary="role_permissions",
        back_populates="permissions"
    )
```

### 3.5 Modelo Trip

**Archivo:** `app/models/trip.py`

```python
from sqlalchemy import Column, Integer, String, DateTime, Numeric, BigInteger, \
    ForeignKey, func
from sqlalchemy.orm import relationship
from datetime import datetime
from decimal import Decimal
from app.models.base import Base

class Trip(Base):
    __tablename__ = "trips"
    
    trip_id = Column(BigInteger, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey("vendors.vendor_id"), nullable=False)
    pickup_datetime = Column(DateTime, nullable=False, index=True)
    dropoff_datetime = Column(DateTime, nullable=False, index=True)
    passenger_count = Column(Integer)
    trip_distance = Column(Numeric(10, 2))
    pickup_location_id = Column(Integer, ForeignKey("taxi_zones.zone_id"), 
                                nullable=False, index=True)
    dropoff_location_id = Column(Integer, ForeignKey("taxi_zones.zone_id"), 
                                 nullable=False, index=True)
    rate_code = Column(Integer)
    store_and_fwd_flag = Column(String(1))
    payment_type_id = Column(Integer, ForeignKey("payment_types.payment_type_id"))
    fare_amount = Column(Numeric(10, 2))
    extra_amount = Column(Numeric(10, 2))
    mta_tax = Column(Numeric(10, 2))
    tip_amount = Column(Numeric(10, 2))
    tolls_amount = Column(Numeric(10, 2))
    improvement_surcharge = Column(Numeric(10, 2))
    congestion_surcharge = Column(Numeric(10, 2))
    airport_fee = Column(Numeric(10, 2))
    total_amount = Column(Numeric(10, 2))
    status_id = Column(Integer, ForeignKey("trip_status.status_id"), 
                       nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relaciones
    vendor = relationship("Vendor", back_populates="trips")
    pickup_zone = relationship("TaxiZone", foreign_keys=[pickup_location_id],
                              back_populates="pickup_trips")
    dropoff_zone = relationship("TaxiZone", foreign_keys=[dropoff_location_id],
                               back_populates="dropoff_trips")
    payment_type = relationship("PaymentType", back_populates="trips")
    status = relationship("TripStatus", back_populates="trips")
    
    @property
    def duration_minutes(self):
        """Calcula duración del viaje en minutos"""
        if self.dropoff_datetime and self.pickup_datetime:
            return int((self.dropoff_datetime - self.pickup_datetime).total_seconds() / 60)
        return None
    
    def __repr__(self):
        return f"<Trip {self.trip_id}>"
```

### 3.6 Otros Modelos Necesarios

**Archivo:** `app/models/taxi_zone.py`

```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class TaxiZone(Base):
    __tablename__ = "taxi_zones"
    
    zone_id = Column(Integer, primary_key=True, index=True)
    borough = Column(String(100))
    zone_name = Column(String(150))
    service_zone = Column(String(100))
    
    # Relaciones
    pickup_trips = relationship("Trip", foreign_keys="Trip.pickup_location_id",
                               back_populates="pickup_zone")
    dropoff_trips = relationship("Trip", foreign_keys="Trip.dropoff_location_id",
                                back_populates="dropoff_zone")
    
    def __repr__(self):
        return f"<TaxiZone {self.zone_name}>"
```

**Archivo:** `app/models/payment_type.py`

```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class PaymentType(Base):
    __tablename__ = "payment_types"
    
    payment_type_id = Column(Integer, primary_key=True, index=True)
    payment_type_name = Column(String(50), unique=True, nullable=False)
    description = Column(String)
    
    # Relaciones
    trips = relationship("Trip", back_populates="payment_type")
    
    def __repr__(self):
        return f"<PaymentType {self.payment_type_name}>"
```

**Archivo:** `app/models/vendor.py`

```python
from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.models.base import Base

class Vendor(Base):
    __tablename__ = "vendors"
    
    vendor_id = Column(Integer, primary_key=True, index=True)
    vendor_name = Column(String(150), nullable=False)
    description = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relaciones
    trips = relationship("Trip", back_populates="vendor")
    
    def __repr__(self):
        return f"<Vendor {self.vendor_name}>"
```

**Archivo:** `app/models/trip_status.py`

```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class TripStatus(Base):
    __tablename__ = "trip_status"
    
    status_id = Column(Integer, primary_key=True, index=True)
    status_name = Column(String(50), unique=True, nullable=False)
    description = Column(String)
    
    # Relaciones
    trips = relationship("Trip", back_populates="status")
    
    def __repr__(self):
        return f"<TripStatus {self.status_name}>"
```

### 3.7 Archivo `__init__.py` para modelos

**Archivo:** `app/models/__init__.py`

```python
from app.models.base import Base
from app.models.user import User
from app.models.role import Role
from app.models.permission import Permission
from app.models.trip import Trip
from app.models.taxi_zone import TaxiZone
from app.models.payment_type import PaymentType
from app.models.trip_status import TripStatus
from app.models.vendor import Vendor

__all__ = [
    "Base",
    "User",
    "Role",
    "Permission",
    "Trip",
    "TaxiZone",
    "PaymentType",
    "TripStatus",
    "Vendor",
]
```

---

## 4. SCHEMAS PYDANTIC

### 4.1 Schemas de Autenticación

**Archivo:** `app/schemas/user.py`

```python
from pydantic import BaseModel, EmailStr, validator
from typing import Optional
from datetime import datetime

class UserLogin(BaseModel):
    username: str
    password: str
    
    @validator('username')
    def username_not_empty(cls, v):
        if not v or len(v.strip()) == 0:
            raise ValueError('Username no puede estar vacío')
        return v

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    username: str
    role_name: str

class UserResponse(BaseModel):
    user_id: int
    username: str
    email: str
    role_id: int
    user_status: str
    created_at: datetime
    
    class Config:
        from_attributes = True
```

### 4.2 Schemas de Viajes

**Archivo:** `app/schemas/trip.py`

```python
from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime
from decimal import Decimal

class TripCreate(BaseModel):
    vendor_id: int
    pickup_datetime: datetime
    dropoff_datetime: datetime
    passenger_count: Optional[int] = None
    trip_distance: Decimal
    pickup_location_id: int
    dropoff_location_id: int
    rate_code: Optional[int] = None
    store_and_fwd_flag: Optional[str] = None
    payment_type_id: int
    fare_amount: Decimal
    extra_amount: Optional[Decimal] = None
    mta_tax: Optional[Decimal] = None
    tip_amount: Optional[Decimal] = None
    tolls_amount: Optional[Decimal] = None
    improvement_surcharge: Optional[Decimal] = None
    congestion_surcharge: Optional[Decimal] = None
    airport_fee: Optional[Decimal] = None
    total_amount: Decimal
    status_id: int
    
    @validator('dropoff_datetime')
    def validate_dropoff_after_pickup(cls, v, values):
        if 'pickup_datetime' in values and v <= values['pickup_datetime']:
            raise ValueError('Dropoff datetime debe ser después de pickup datetime')
        return v
    
    @validator('trip_distance')
    def validate_positive_distance(cls, v):
        if v <= 0:
            raise ValueError('Trip distance debe ser positivo')
        return v
    
    @validator('total_amount')
    def validate_positive_total(cls, v):
        if v < 0:
            raise ValueError('Total amount no puede ser negativo')
        return v

class TripResponse(BaseModel):
    trip_id: int
    vendor_id: int
    pickup_datetime: datetime
    dropoff_datetime: datetime
    passenger_count: Optional[int]
    trip_distance: Decimal
    pickup_location_id: int
    dropoff_location_id: int
    payment_type_id: Optional[int]
    fare_amount: Decimal
    total_amount: Decimal
    status_id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class TripDetailResponse(TripResponse):
    """Respuesta detallada con relaciones"""
    vendor_name: str
    pickup_zone_name: str
    dropoff_zone_name: str
    payment_type_name: Optional[str]
    status_name: str
    duration_minutes: Optional[int]

class TripFilter(BaseModel):
    """Criterios de filtrado para viajes"""
    pickup_datetime_start: Optional[datetime] = None
    pickup_datetime_end: Optional[datetime] = None
    pickup_location_id: Optional[int] = None
    dropoff_location_id: Optional[int] = None
    payment_type_id: Optional[int] = None
    rate_code: Optional[int] = None
    trip_distance_min: Optional[Decimal] = None
    trip_distance_max: Optional[Decimal] = None
    vendor_id: Optional[int] = None
    status_id: Optional[int] = None
    page: int = 1
    page_size: int = 50
    order_by: str = "pickup_datetime"
    order_direction: str = "DESC"
    
    @validator('page')
    def validate_page(cls, v):
        if v < 1:
            raise ValueError('Page debe ser >= 1')
        return v
    
    @validator('page_size')
    def validate_page_size(cls, v):
        if v < 1 or v > 500:
            raise ValueError('Page size debe estar entre 1 y 500')
        return v

class PaginatedResponse(BaseModel):
    """Respuesta paginada genérica"""
    total: int
    page: int
    page_size: int
    total_pages: int
    data: list
```

### 4.3 Schemas de Estadísticas

**Archivo:** `app/schemas/statistics.py`

```python
from pydantic import BaseModel
from typing import List, Dict, Optional
from decimal import Decimal
from datetime import datetime

class StatisticsKPI(BaseModel):
    """KPIs principales"""
    total_trips: int
    avg_trip_distance: Decimal
    avg_trip_duration_minutes: int
    avg_fare_amount: Decimal
    total_revenue: Decimal
    total_tips: Decimal

class TripsByHour(BaseModel):
    hour: int
    count: int

class DistributionByPaymentType(BaseModel):
    payment_type: str
    count: int
    percentage: Decimal

class ZoneStats(BaseModel):
    zone_id: int
    zone_name: str
    pickup_count: int
    dropoff_count: int
    avg_fare: Decimal

class StatisticsResponse(BaseModel):
    """Respuesta completa de estadísticas"""
    period_start: datetime
    period_end: datetime
    kpi: StatisticsKPI
    trips_by_hour: List[TripsByHour]
    payment_distribution: List[DistributionByPaymentType]
    top_zones: List[ZoneStats]
    
    class Config:
        from_attributes = True
```

---

## 5. CONFIGURACIÓN DE SEGURIDAD

### 5.1 Seguridad y JWT

**Archivo:** `app/core/security.py`

```python
from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import ValidationError
from app.settings import settings

# Contexto de encriptación
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Funciones de hash
def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

# Funciones JWT
def create_access_token(
    data: dict, 
    expires_delta: Optional[timedelta] = None
) -> str:
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode,
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )
    return encoded_jwt

def decode_access_token(token: str) -> Optional[dict]:
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM]
        )
        return payload
    except JWTError:
        return None
```

### 5.2 Dependencias y Middleware

**Archivo:** `app/core/dependencies.py`

```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthCredentials
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.core.security import decode_access_token
from app.models.user import User
from app.models.role import Role
from app.crud.user import get_user_by_id

security = HTTPBearer()

async def get_current_user(
    credentials: HTTPAuthCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    token = credentials.credentials
    payload = decode_access_token(token)
    
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user_id: int = payload.get("sub")
    if not user_id:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    user = get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
        )
    
    if user.user_status != "ACTIVE":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User is not active",
        )
    
    return user

async def get_current_admin_user(
    current_user: User = Depends(get_current_user)
) -> User:
    if current_user.role.role_name != "ADMIN":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only admins can access this resource",
        )
    return current_user

async def check_permission(
    current_user: User = Depends(get_current_user),
    required_permission: str = None
) -> User:
    if required_permission:
        permissions = {p.permission_name for p in current_user.role.permissions}
        if required_permission not in permissions:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"User does not have permission: {required_permission}",
            )
    return current_user
```

---

## 6. CRUD OPERATIONS

### 6.1 CRUD Base

**Archivo:** `app/crud/base.py`

```python
from sqlalchemy.orm import Session
from sqlalchemy import select
from typing import TypeVar, Generic, Type, Optional, List

ModelType = TypeVar("ModelType")
CreateSchemaType = TypeVar("CreateSchemaType")
UpdateSchemaType = TypeVar("UpdateSchemaType")

class CRUDBase(Generic[ModelType, CreateSchemaType, UpdateSchemaType]):
    def __init__(self, model: Type[ModelType]):
        self.model = model
    
    def get(self, db: Session, id: int) -> Optional[ModelType]:
        return db.query(self.model).filter(
            self.model.id == id
        ).first()
    
    def get_multi(
        self, db: Session, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        return db.query(self.model).offset(skip).limit(limit).all()
    
    def create(self, db: Session, obj_in: CreateSchemaType) -> ModelType:
        db_obj = self.model(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def update(
        self, db: Session, db_obj: ModelType, obj_in: UpdateSchemaType
    ) -> ModelType:
        update_data = obj_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj
    
    def delete(self, db: Session, id: int) -> ModelType:
        obj = db.query(self.model).filter(self.model.id == id).first()
        db.delete(obj)
        db.commit()
        return obj
```

### 6.2 CRUD User

**Archivo:** `app/crud/user.py`

```python
from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserLogin
from app.core.security import get_password_hash, verify_password
from typing import Optional

class CRUDUser:
    @staticmethod
    def get_user_by_username(db: Session, username: str) -> Optional[User]:
        return db.query(User).filter(User.username == username).first()
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
        return db.query(User).filter(User.user_id == user_id).first()
    
    @staticmethod
    def authenticate_user(
        db: Session, username: str, password: str
    ) -> Optional[User]:
        user = CRUDUser.get_user_by_username(db, username)
        if not user:
            return None
        if not verify_password(password, user.password_hash):
            return None
        return user
    
    @staticmethod
    def create_user(db: Session, username: str, email: str, password: str, role_id: int) -> User:
        hashed_password = get_password_hash(password)
        db_user = User(
            username=username,
            email=email,
            password_hash=hashed_password,
            role_id=role_id,
            user_status="ACTIVE"
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

# Instancia singleton
user_crud = CRUDUser()

# Funciones wrapper
def get_user_by_username(db: Session, username: str) -> Optional[User]:
    return user_crud.get_user_by_username(db, username)

def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
    return user_crud.get_user_by_id(db, user_id)

def authenticate_user(db: Session, username: str, password: str) -> Optional[User]:
    return user_crud.authenticate_user(db, username, password)
```

### 6.3 CRUD Trip

**Archivo:** `app/crud/trip.py`

```python
from sqlalchemy.orm import Session
from sqlalchemy import and_, or_, desc, asc
from app.models.trip import Trip
from app.schemas.trip import TripCreate, TripFilter
from typing import List, Tuple, Optional
from datetime import datetime

class CRUDTrip:
    @staticmethod
    def get_trip(db: Session, trip_id: int) -> Optional[Trip]:
        return db.query(Trip).filter(Trip.trip_id == trip_id).first()
    
    @staticmethod
    def create_trip(db: Session, trip_in: TripCreate) -> Trip:
        db_trip = Trip(**trip_in.dict())
        db.add(db_trip)
        db.commit()
        db.refresh(db_trip)
        return db_trip
    
    @staticmethod
    def get_filtered_trips(
        db: Session, filter_params: TripFilter
    ) -> Tuple[List[Trip], int]:
        """
        Obtiene viajes filtrados con paginación
        Retorna: (lista de viajes, total de registros)
        """
        query = db.query(Trip)
        
        # Aplicar filtros
        if filter_params.pickup_datetime_start:
            query = query.filter(Trip.pickup_datetime >= filter_params.pickup_datetime_start)
        
        if filter_params.pickup_datetime_end:
            query = query.filter(Trip.pickup_datetime <= filter_params.pickup_datetime_end)
        
        if filter_params.pickup_location_id:
            query = query.filter(Trip.pickup_location_id == filter_params.pickup_location_id)
        
        if filter_params.dropoff_location_id:
            query = query.filter(Trip.dropoff_location_id == filter_params.dropoff_location_id)
        
        if filter_params.payment_type_id:
            query = query.filter(Trip.payment_type_id == filter_params.payment_type_id)
        
        if filter_params.rate_code:
            query = query.filter(Trip.rate_code == filter_params.rate_code)
        
        if filter_params.trip_distance_min:
            query = query.filter(Trip.trip_distance >= filter_params.trip_distance_min)
        
        if filter_params.trip_distance_max:
            query = query.filter(Trip.trip_distance <= filter_params.trip_distance_max)
        
        if filter_params.vendor_id:
            query = query.filter(Trip.vendor_id == filter_params.vendor_id)
        
        if filter_params.status_id:
            query = query.filter(Trip.status_id == filter_params.status_id)
        
        # Contar total
        total = query.count()
        
        # Ordenamiento
        order_column = getattr(Trip, filter_params.order_by, Trip.pickup_datetime)
        if filter_params.order_direction.upper() == "DESC":
            query = query.order_by(desc(order_column))
        else:
            query = query.order_by(asc(order_column))
        
        # Paginación
        offset = (filter_params.page - 1) * filter_params.page_size
        trips = query.offset(offset).limit(filter_params.page_size).all()
        
        return trips, total

# Instancia singleton
trip_crud = CRUDTrip()
```

---

## 7. SERVICIOS (Lógica de Negocio)

### 7.1 Servicio de Autenticación

**Archivo:** `app/services/auth_service.py`

```python
from sqlalchemy.orm import Session
from app.crud.user import authenticate_user
from app.core.security import create_access_token
from app.schemas.user import UserLogin, TokenResponse
from app.models.user import User
from typing import Optional
from datetime import timedelta

class AuthService:
    @staticmethod
    def login(db: Session, credentials: UserLogin) -> Optional[TokenResponse]:
        user = authenticate_user(db, credentials.username, credentials.password)
        if not user:
            return None
        
        access_token_expires = timedelta(minutes=30)
        access_token = create_access_token(
            data={"sub": str(user.user_id)},
            expires_delta=access_token_expires
        )
        
        return TokenResponse(
            access_token=access_token,
            token_type="bearer",
            user_id=user.user_id,
            username=user.username,
            role_name=user.role.role_name
        )

auth_service = AuthService()
```

### 7.2 Servicio de Filtrado

**Archivo:** `app/services/filter_service.py`

```python
from sqlalchemy.orm import Session
from app.crud.trip import trip_crud
from app.schemas.trip import TripFilter, TripDetailResponse, PaginatedResponse
from typing import List
from decimal import Decimal

class FilterService:
    @staticmethod
    def filter_trips(db: Session, filter_params: TripFilter) -> PaginatedResponse:
        trips, total = trip_crud.get_filtered_trips(db, filter_params)
        
        # Convertir a respuestas detalladas
        trip_responses = []
        for trip in trips:
            trip_responses.append(TripDetailResponse(
                trip_id=trip.trip_id,
                vendor_id=trip.vendor_id,
                vendor_name=trip.vendor.vendor_name if trip.vendor else "N/A",
                pickup_datetime=trip.pickup_datetime,
                dropoff_datetime=trip.dropoff_datetime,
                passenger_count=trip.passenger_count,
                trip_distance=trip.trip_distance,
                pickup_location_id=trip.pickup_location_id,
                pickup_zone_name=trip.pickup_zone.zone_name if trip.pickup_zone else "N/A",
                dropoff_location_id=trip.dropoff_location_id,
                dropoff_zone_name=trip.dropoff_zone.zone_name if trip.dropoff_zone else "N/A",
                payment_type_id=trip.payment_type_id,
                payment_type_name=trip.payment_type.payment_type_name if trip.payment_type else "N/A",
                fare_amount=trip.fare_amount,
                total_amount=trip.total_amount,
                status_id=trip.status_id,
                status_name=trip.status.status_name if trip.status else "N/A",
                created_at=trip.created_at,
                duration_minutes=trip.duration_minutes
            ))
        
        total_pages = (total + filter_params.page_size - 1) // filter_params.page_size
        
        return PaginatedResponse(
            total=total,
            page=filter_params.page,
            page_size=filter_params.page_size,
            total_pages=total_pages,
            data=trip_responses
        )

filter_service = FilterService()
```

### 7.3 Servicio de Estadísticas

**Archivo:** `app/services/statistics_service.py`

```python
from sqlalchemy.orm import Session
from sqlalchemy import func, extract
from app.models.trip import Trip
from app.schemas.statistics import (
    StatisticsResponse, StatisticsKPI, TripsByHour,
    DistributionByPaymentType, ZoneStats
)
from typing import Optional
from datetime import datetime
from decimal import Decimal

class StatisticsService:
    @staticmethod
    def generate_statistics(
        db: Session,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> StatisticsResponse:
        # Aplicar filtros de fecha si se proporcionan
        query_base = db.query(Trip)
        if start_date:
            query_base = query_base.filter(Trip.pickup_datetime >= start_date)
        if end_date:
            query_base = query_base.filter(Trip.pickup_datetime <= end_date)
        
        # Calcular KPIs
        kpi = StatisticsService._calculate_kpis(query_base)
        
        # Obtener viajes por hora
        trips_by_hour = StatisticsService._get_trips_by_hour(query_base)
        
        # Distribución por tipo de pago
        payment_dist = StatisticsService._get_payment_distribution(query_base)
        
        # Top zonas
        top_zones = StatisticsService._get_top_zones(query_base)
        
        return StatisticsResponse(
            period_start=start_date or datetime.min,
            period_end=end_date or datetime.now(),
            kpi=kpi,
            trips_by_hour=trips_by_hour,
            payment_distribution=payment_dist,
            top_zones=top_zones
        )
    
    @staticmethod
    def _calculate_kpis(query) -> StatisticsKPI:
        result = query.with_entities(
            func.count(Trip.trip_id).label('total_trips'),
            func.avg(Trip.trip_distance).label('avg_distance'),
            func.avg(
                func.extract('epoch', Trip.dropoff_datetime - Trip.pickup_datetime) / 60
            ).label('avg_duration'),
            func.avg(Trip.fare_amount).label('avg_fare'),
            func.sum(Trip.total_amount).label('total_revenue'),
            func.sum(Trip.tip_amount).label('total_tips')
        ).first()
        
        return StatisticsKPI(
            total_trips=result.total_trips or 0,
            avg_trip_distance=Decimal(str(result.avg_distance or 0)),
            avg_trip_duration_minutes=int(result.avg_duration or 0),
            avg_fare_amount=Decimal(str(result.avg_fare or 0)),
            total_revenue=Decimal(str(result.total_revenue or 0)),
            total_tips=Decimal(str(result.total_tips or 0))
        )
    
    @staticmethod
    def _get_trips_by_hour(query) -> list:
        results = query.with_entities(
            extract('hour', Trip.pickup_datetime).label('hour'),
            func.count(Trip.trip_id).label('count')
        ).group_by(extract('hour', Trip.pickup_datetime)).all()
        
        return [TripsByHour(hour=int(r.hour), count=r.count) for r in results]
    
    @staticmethod
    def _get_payment_distribution(query) -> list:
        total = query.count()
        results = query.with_entities(
            Trip.payment_type_id,
            func.count(Trip.trip_id).label('count')
        ).group_by(Trip.payment_type_id).all()
        
        distribution = []
        for payment_type_id, count in results:
            percentage = Decimal(str(count / total * 100)) if total > 0 else Decimal(0)
            # Obtener nombre del tipo de pago (requiere join)
            distribution.append(DistributionByPaymentType(
                payment_type=f"Type {payment_type_id}",
                count=count,
                percentage=percentage
            ))
        
        return distribution
    
    @staticmethod
    def _get_top_zones(query, limit: int = 10) -> list:
        results = query.with_entities(
            Trip.pickup_location_id,
            func.count(Trip.trip_id).label('pickup_count'),
            func.avg(Trip.fare_amount).label('avg_fare')
        ).group_by(Trip.pickup_location_id).order_by(
            func.count(Trip.trip_id).desc()
        ).limit(limit).all()
        
        zones = []
        for location_id, pickup_count, avg_fare in results:
            zones.append(ZoneStats(
                zone_id=location_id,
                zone_name=f"Zone {location_id}",  # Requiere join con taxi_zones
                pickup_count=pickup_count,
                dropoff_count=0,  # Calcular por separado
                avg_fare=Decimal(str(avg_fare or 0))
            ))
        
        return zones

statistics_service = StatisticsService()
```

---

## 8. CONFIGURACIÓN DE BASE DE DATOS

### 8.1 Sesión y Engine

**Archivo:** `app/db/session.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from app.settings import settings
import logging

# Crear engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.SQLALCHEMY_ECHO,
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True
)

# Crear SessionLocal
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """Dependencia para obtener sesión de BD"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

logger = logging.getLogger(__name__)
logger.info(f"Connected to database: {settings.DATABASE_URL}")
```

---

## 9. ENDPOINTS (RUTAS FastAPI)

### 9.1 Endpoints de Autenticación

**Archivo:** `app/api/v1/endpoints/auth.py`

```python
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.user import UserLogin, TokenResponse, UserResponse
from app.services.auth_service import auth_service
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenResponse)
async def login(credentials: UserLogin, db: Session = Depends(get_db)):
    """
    Endpoint de login
    Retorna token JWT si las credenciales son válidas
    """
    token_response = auth_service.login(db, credentials)
    if not token_response:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales inválidas",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return token_response

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Endpoint para obtener información del usuario actual
    """
    return UserResponse.from_orm(current_user)

@router.post("/logout")
async def logout(current_user: User = Depends(get_current_user)):
    """
    Endpoint de logout (puede ser sin operación si uses JWT stateless)
    """
    return {"message": "Logout exitoso"}
```

### 9.2 Endpoints de Viajes

**Archivo:** `app/api/v1/endpoints/trips.py`

```python
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.trip import (
    TripCreate, TripResponse, TripFilter, PaginatedResponse
)
from app.crud.trip import trip_crud
from app.services.filter_service import filter_service
from app.core.dependencies import get_current_user, check_permission
from app.models.user import User
from typing import Optional
from datetime import datetime

router = APIRouter(prefix="/trips", tags=["trips"])

@router.post(
    "",
    response_model=TripResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_trip(
    trip_in: TripCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(check_permission)
):
    """
    CU01: Registrar viaje
    Crea un nuevo registro de viaje
    """
    try:
        trip = trip_crud.create_trip(db, trip_in)
        return TripResponse.from_orm(trip)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error al crear viaje: {str(e)}"
        )

@router.get("", response_model=PaginatedResponse)
async def get_trips(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    CU02: Consultar viajes
    Obtiene lista paginada de todos los viajes
    """
    filter_params = TripFilter(page=page, page_size=page_size)
    result = filter_service.filter_trips(db, filter_params)
    return result

@router.get("/{trip_id}", response_model=TripResponse)
async def get_trip(
    trip_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Obtiene un viaje específico por ID
    """
    trip = trip_crud.get_trip(db, trip_id)
    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Viaje no encontrado"
        )
    return TripResponse.from_orm(trip)

@router.post("/filter", response_model=PaginatedResponse)
async def filter_trips(
    filter_params: TripFilter,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    CU05: Filtrar viajes
    Obtiene viajes filtrados según criterios especificados
    """
    result = filter_service.filter_trips(db, filter_params)
    return result
```

### 9.3 Endpoints de Estadísticas

**Archivo:** `app/api/v1/endpoints/statistics.py`

```python
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.statistics import StatisticsResponse
from app.services.statistics_service import statistics_service
from app.core.dependencies import get_current_user
from app.models.user import User
from typing import Optional
from datetime import datetime

router = APIRouter(prefix="/statistics", tags=["statistics"])

@router.get("/trips", response_model=StatisticsResponse)
async def get_trip_statistics(
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    CU13: Generar estadísticas de viajes
    Genera indicadores y estadísticas del sistema
    """
    stats = statistics_service.generate_statistics(db, start_date, end_date)
    return stats
```

---

## 10. APLICACIÓN PRINCIPAL

### 10.1 Main.py

**Archivo:** `app/main.py`

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import logging
from pathlib import Path

from app.settings import settings
from app.db.session import engine
from app.models.base import Base
from app.api.api import router as api_router

# Configurar logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Crear aplicación FastAPI
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)

# Crear tablas (solo si no existen)
Base.metadata.create_all(bind=engine)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Montar archivos estáticos
static_dir = Path(__file__).parent.parent / "static"
if static_dir.exists():
    app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

# Incluir rutas de API
app.include_router(api_router)

# Ruta raíz
@app.get("/")
async def root():
    return {"message": "TaxiFlow API v0.1.0"}

# Health check
@app.get("/health")
async def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG
    )
```

### 10.2 API Router

**Archivo:** `app/api/api.py`

```python
from fastapi import APIRouter
from app.api.v1.endpoints import auth, trips, statistics

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth.router)
api_router.include_router(trips.router)
api_router.include_router(statistics.router)
```

### 10.3 Settings

**Archivo:** `app/settings.py`

```python
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # Application
    APP_NAME: str = "TaxiFlow"
    APP_VERSION: str = "0.1.0"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = "postgresql://admin1:password@localhost:5432/taxiflow"
    SQLALCHEMY_ECHO: bool = False
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:8000", "http://localhost:3000"]
    
    # Server
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
```

---

Continúa en la PARTE 2...

