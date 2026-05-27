-- Script de inicialización para TaxiFlow
-- Este script crea todas las tablas necesarias para el sistema

-- ============ CREAR EXTENSIONES ============
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ============ CREAR TABLA ROLES ============
CREATE TABLE IF NOT EXISTS public.roles
(
    role_id     SERIAL PRIMARY KEY,
    role_name   VARCHAR(50) UNIQUE NOT NULL,
    description TEXT
);

-- ============ CREAR TABLA PERMISSIONS ============
CREATE TABLE IF NOT EXISTS public.permissions
(
    permission_id   SERIAL PRIMARY KEY,
    permission_name VARCHAR(100) UNIQUE NOT NULL,
    description     TEXT
);

-- ============ CREAR TABLA ROLE_PERMISSIONS ============
CREATE TABLE IF NOT EXISTS public.role_permissions
(
    role_permission_id SERIAL PRIMARY KEY,
    role_id            INTEGER NOT NULL REFERENCES public.roles ON DELETE CASCADE,
    permission_id      INTEGER NOT NULL REFERENCES public.permissions ON DELETE CASCADE,
    assigned_at        TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (role_id, permission_id)
);

-- ============ CREAR TABLA USERS ============
CREATE TABLE IF NOT EXISTS public.users
(
    user_id         SERIAL PRIMARY KEY,
    username        VARCHAR(50) UNIQUE NOT NULL,
    email           VARCHAR(120) UNIQUE NOT NULL,
    password_hash   TEXT NOT NULL,
    role_id         INTEGER NOT NULL REFERENCES public.roles ON DELETE RESTRICT,
    user_status     VARCHAR(20) DEFAULT 'ACTIVE',
    last_login      TIMESTAMP,
    failed_attempts INTEGER DEFAULT 0,
    session_status  VARCHAR(20) DEFAULT 'OFFLINE',
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============ CREAR TABLA VENDORS ============
CREATE TABLE IF NOT EXISTS public.vendors
(
    vendor_id   INTEGER NOT NULL PRIMARY KEY,
    vendor_name VARCHAR(150) NOT NULL,
    description TEXT,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============ CREAR TABLA TRIP_STATUS ============
CREATE TABLE IF NOT EXISTS public.trip_status
(
    status_id   SERIAL PRIMARY KEY,
    status_name VARCHAR(50) UNIQUE NOT NULL,
    description TEXT
);

-- ============ CREAR TABLA PAYMENT_TYPES ============
CREATE TABLE IF NOT EXISTS public.payment_types
(
    payment_type_id   SERIAL PRIMARY KEY,
    payment_type_name VARCHAR(50) UNIQUE NOT NULL,
    description       TEXT
);

-- ============ CREAR TABLA TAXI_ZONES ============
CREATE TABLE IF NOT EXISTS public.taxi_zones
(
    zone_id      INTEGER NOT NULL PRIMARY KEY,
    borough      VARCHAR(100),
    zone_name    VARCHAR(150),
    service_zone VARCHAR(100)
);

-- ============ CREAR TABLA TRIPS ============
CREATE TABLE IF NOT EXISTS public.trips
(
    trip_id               BIGSERIAL PRIMARY KEY,
    vendor_id             INTEGER NOT NULL REFERENCES public.vendors,
    pickup_datetime       TIMESTAMP NOT NULL,
    dropoff_datetime      TIMESTAMP NOT NULL,
    passenger_count       INTEGER CHECK (passenger_count >= 0),
    trip_distance         NUMERIC(10, 2) CHECK (trip_distance >= 0),
    pickup_location_id    INTEGER NOT NULL REFERENCES public.taxi_zones,
    dropoff_location_id   INTEGER NOT NULL REFERENCES public.taxi_zones,
    rate_code             INTEGER,
    store_and_fwd_flag    CHAR,
    payment_type_id       INTEGER REFERENCES public.payment_types,
    fare_amount           NUMERIC(10, 2),
    extra_amount          NUMERIC(10, 2),
    mta_tax               NUMERIC(10, 2),
    tip_amount            NUMERIC(10, 2),
    tolls_amount          NUMERIC(10, 2),
    improvement_surcharge NUMERIC(10, 2),
    congestion_surcharge  NUMERIC(10, 2),
    airport_fee           NUMERIC(10, 2),
    total_amount          NUMERIC(10, 2) CHECK (total_amount >= 0),
    status_id             INTEGER NOT NULL REFERENCES public.trip_status,
    created_at            TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============ CREAR ÍNDICES ============
CREATE INDEX IF NOT EXISTS idx_trips_pickup_datetime ON public.trips (pickup_datetime);
CREATE INDEX IF NOT EXISTS idx_trips_dropoff_datetime ON public.trips (dropoff_datetime);
CREATE INDEX IF NOT EXISTS idx_trips_pickup_location ON public.trips (pickup_location_id);
CREATE INDEX IF NOT EXISTS idx_trips_dropoff_location ON public.trips (dropoff_location_id);
CREATE INDEX IF NOT EXISTS idx_trips_vendor ON public.trips (vendor_id);
CREATE INDEX IF NOT EXISTS idx_trips_payment_type ON public.trips (payment_type_id);
CREATE INDEX IF NOT EXISTS idx_trips_status ON public.trips (status_id);
CREATE INDEX IF NOT EXISTS idx_users_username ON public.users (username);
CREATE INDEX IF NOT EXISTS idx_users_email ON public.users (email);

-- ============ CREAR TABLA PAYMENTS ============
CREATE TABLE IF NOT EXISTS public.payments
(
    payment_id       BIGSERIAL PRIMARY KEY,
    trip_id          BIGINT NOT NULL REFERENCES public.trips ON DELETE CASCADE,
    payment_type_id  INTEGER NOT NULL REFERENCES public.payment_types,
    payment_amount   NUMERIC(10, 2) NOT NULL CHECK (payment_amount >= 0),
    tip_amount       NUMERIC(10, 2),
    tax_amount       NUMERIC(10, 2),
    surcharge_amount NUMERIC(10, 2),
    payment_status   VARCHAR(30) DEFAULT 'COMPLETED',
    payment_date     TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    created_at       TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_payments_trip ON public.payments (trip_id);

-- ============ CREAR TABLA REPORTS ============
CREATE TABLE IF NOT EXISTS public.reports
(
    report_id     SERIAL PRIMARY KEY,
    report_name   VARCHAR(150) NOT NULL,
    report_type   VARCHAR(100),
    generated_by  INTEGER NOT NULL REFERENCES public.users,
    generated_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    parameters    JSONB,
    file_path     TEXT,
    report_status VARCHAR(30) DEFAULT 'GENERATED'
);

CREATE INDEX IF NOT EXISTS idx_reports_generated_by ON public.reports (generated_by);

-- ============ CREAR TABLA OPERATIONAL_INDICATORS ============
CREATE TABLE IF NOT EXISTS public.operational_indicators
(
    indicator_id    SERIAL PRIMARY KEY,
    indicator_name  VARCHAR(150) NOT NULL,
    indicator_type  VARCHAR(100),
    indicator_value NUMERIC(15, 2),
    generated_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    report_id       INTEGER REFERENCES public.reports ON DELETE SET NULL,
    description     TEXT
);

CREATE INDEX IF NOT EXISTS idx_operational_indicators_report ON public.operational_indicators (report_id);

-- ============ CREAR TABLA SYSTEM_PARAMETERS ============
CREATE TABLE IF NOT EXISTS public.system_parameters
(
    parameter_id    SERIAL PRIMARY KEY,
    parameter_name  VARCHAR(100) UNIQUE NOT NULL,
    parameter_value TEXT NOT NULL,
    description     TEXT,
    updated_by      INTEGER REFERENCES public.users ON DELETE SET NULL,
    updated_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============ FINALIZADO ============
COMMIT;

