-- ============ INSERTAR ROLES ============
INSERT INTO roles (role_id, role_name, description) VALUES
(1, 'ADMIN', 'Administrador del sistema'),
(2, 'OPERATOR', 'Operador de despacho'),
(3, 'ANALYST', 'Analista de datos'),
(4, 'SUPERVISOR', 'Supervisor de operaciones')
ON CONFLICT DO NOTHING;

-- ============ INSERTAR USUARIOS DE PRUEBA ============
-- Contraseñas hasheadas con bcrypt (todas: password123)
INSERT INTO users (username, email, password_hash, role_id, user_status) VALUES
('admin', 'admin@taxiflow.local', '$2b$12$K2gL6tZj7mH9qKpL8nM5Je8Rm.u7q7h3W6N3p5Q2R8S1t4U9v6w0S', 1, 'ACTIVE'),
('operator1', 'op1@taxiflow.local', '$2b$12$K2gL6tZj7mH9qKpL8nM5Je8Rm.u7q7h3W6N3p5Q2R8S1t4U9v6w0S', 2, 'ACTIVE'),
('analyst1', 'analyst1@taxiflow.local', '$2b$12$K2gL6tZj7mH9qKpL8nM5Je8Rm.u7q7h3W6N3p5Q2R8S1t4U9v6w0S', 3, 'ACTIVE'),
('supervisor1', 'sup1@taxiflow.local', '$2b$12$K2gL6tZj7mH9qKpL8nM5Je8Rm.u7q7h3W6N3p5Q2R8S1t4U9v6w0S', 4, 'ACTIVE')
ON CONFLICT DO NOTHING;

-- ============ INSERTAR VENDORS ============
INSERT INTO vendors (vendor_id, vendor_name, description) VALUES
(1, 'Creative Mobile Technologies', 'Vendor oficial NYC'),
(2, 'VeriFone Transportation Solutions', 'Vendor oficial NYC')
ON CONFLICT DO NOTHING;

-- ============ INSERTAR ESTADOS DE VIAJE ============
INSERT INTO trip_status (status_id, status_name, description) VALUES
(1, 'COMPLETED', 'Viaje completado'),
(2, 'CANCELLED', 'Viaje cancelado'),
(3, 'IN_PROGRESS', 'Viaje en progreso'),
(4, 'PENDING_REVIEW', 'Pendiente de revisión')
ON CONFLICT DO NOTHING;

-- ============ INSERTAR TIPOS DE PAGO ============
INSERT INTO payment_types (payment_type_id, payment_type_name, description) VALUES
(1, 'Credit card', 'Pago con tarjeta de crédito'),
(2, 'Cash', 'Pago en efectivo'),
(3, 'No charge', 'Sin costo'),
(4, 'Dispute', 'En disputa'),
(5, 'Unknown', 'Desconocido'),
(6, 'Voided trip', 'Viaje cancelado')
ON CONFLICT DO NOTHING;

-- ============ INSERTAR PERMISOS ============
INSERT INTO permissions (permission_id, permission_name, description) VALUES
(1, 'VIEW_TRIPS', 'Ver viajes'),
(2, 'CREATE_TRIP', 'Crear viaje'),
(3, 'EDIT_TRIP', 'Editar viaje'),
(4, 'DELETE_TRIP', 'Eliminar viaje'),
(5, 'VIEW_REPORTS', 'Ver reportes'),
(6, 'GENERATE_REPORTS', 'Generar reportes'),
(7, 'VIEW_STATISTICS', 'Ver estadísticas'),
(8, 'VIEW_PAYMENTS', 'Ver pagos'),
(9, 'MANAGE_USERS', 'Gestionar usuarios'),
(10, 'MANAGE_ROLES', 'Gestionar roles')
ON CONFLICT DO NOTHING;

-- ============ ASIGNAR PERMISOS A ROLES ============

-- ADMIN: todos los permisos
INSERT INTO role_permissions (role_id, permission_id)
SELECT 1, permission_id FROM permissions
ON CONFLICT DO NOTHING;

-- OPERATOR: crear y ver viajes
INSERT INTO role_permissions (role_id, permission_id)
SELECT 2, permission_id FROM permissions
WHERE permission_name IN ('VIEW_TRIPS', 'CREATE_TRIP', 'EDIT_TRIP')
ON CONFLICT DO NOTHING;

-- ANALYST: ver reportes y estadísticas
INSERT INTO role_permissions (role_id, permission_id)
SELECT 3, permission_id FROM permissions
WHERE permission_name IN ('VIEW_TRIPS', 'VIEW_REPORTS', 'VIEW_STATISTICS')
ON CONFLICT DO NOTHING;

-- SUPERVISOR: supervisar operaciones
INSERT INTO role_permissions (role_id, permission_id)
SELECT 4, permission_id FROM permissions
WHERE permission_name IN ('VIEW_TRIPS', 'VIEW_REPORTS', 'VIEW_STATISTICS', 'VIEW_PAYMENTS')
ON CONFLICT DO NOTHING;

