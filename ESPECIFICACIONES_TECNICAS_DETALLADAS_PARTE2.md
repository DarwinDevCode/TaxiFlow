# ESPECIFICACIONES TÉCNICAS DETALLADAS - TAXIFLOW 25%
## PARTE 2: TEMPLATES, FRONTEND Y DEPLOYMENT

---

## 11. TEMPLATES JINJA2

### 11.1 Layout Base

**Archivo:** `templates/base.html`

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}TaxiFlow - Gestión Operacional de Viajes{% endblock %}</title>
    
    <!-- Bootstrap CSS -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.js"></script>
    
    <!-- Custom CSS -->
    <link rel="stylesheet" href="{{ url_for('static', path='css/main.css') }}">
    
    {% block extra_css %}{% endblock %}
</head>
<body>
    <!-- Navbar -->
    {% include "components/navbar.html" %}
    
    <!-- Container principal -->
    <div class="container-fluid">
        <div class="row">
            <!-- Sidebar -->
            {% if current_user %}
                {% include "components/sidebar.html" %}
            {% endif %}
            
            <!-- Contenido principal -->
            <main class="col-md-9 ms-sm-auto col-lg-10 px-md-4">
                <!-- Alertas -->
                {% include "components/alerts.html" %}
                
                <!-- Contenido específico de la página -->
                {% block content %}{% endblock %}
            </main>
        </div>
    </div>
    
    <!-- Footer -->
    {% include "components/footer.html" %}
    
    <!-- Bootstrap JS -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    
    <!-- Custom JS -->
    <script src="{{ url_for('static', path='js/main.js') }}"></script>
    
    {% block extra_js %}{% endblock %}
</body>
</html>
```

### 11.2 Página de Login

**Archivo:** `templates/login.html`

```html
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>TaxiFlow - Login</title>
    
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link rel="stylesheet" href="{{ url_for('static', path='css/login.css') }}">
</head>
<body class="login-page">
    <div class="login-container">
        <div class="login-card">
            <div class="login-header">
                <h1>TaxiFlow</h1>
                <p class="text-muted">Sistema de Gestión Operacional de Viajes en Taxi</p>
            </div>
            
            <form id="loginForm" method="POST" action="/api/v1/auth/login">
                <div class="mb-3">
                    <label for="username" class="form-label">Usuario</label>
                    <input 
                        type="text" 
                        class="form-control" 
                        id="username" 
                        name="username" 
                        placeholder="Ingrese su usuario"
                        required
                    >
                </div>
                
                <div class="mb-3">
                    <label for="password" class="form-label">Contraseña</label>
                    <input 
                        type="password" 
                        class="form-control" 
                        id="password" 
                        name="password" 
                        placeholder="Ingrese su contraseña"
                        required
                    >
                </div>
                
                <div id="error-message" class="alert alert-danger" role="alert" style="display: none;"></div>
                
                <button type="submit" class="btn btn-primary w-100 mb-3">Iniciar Sesión</button>
            </form>
            
            <div class="login-footer">
                <small class="text-muted">
                    Versión 0.1.0 - © 2024 TaxiFlow
                </small>
            </div>
        </div>
    </div>
    
    <script src="{{ url_for('static', path='js/auth.js') }}"></script>
</body>
</html>
```

### 11.3 Dashboard Principal

**Archivo:** `templates/dashboard.html`

```html
{% extends "base.html" %}

{% block title %}Dashboard - TaxiFlow{% endblock %}

{% block content %}
<div class="dashboard-header mb-4">
    <h1>Dashboard</h1>
    <p class="text-muted">Bienvenido, {{ current_user.username }}</p>
</div>

<!-- KPIs -->
<div class="row mb-4">
    <div class="col-md-3">
        <div class="card kpi-card">
            <div class="card-body">
                <h6 class="card-title text-muted">Total de Viajes</h6>
                <h2 class="card-value" id="total-trips">0</h2>
                <small class="text-success">+12% respecto a mes anterior</small>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card kpi-card">
            <div class="card-body">
                <h6 class="card-title text-muted">Ingresos Totales</h6>
                <h2 class="card-value" id="total-revenue">$0.00</h2>
                <small class="text-success">+8% respecto a mes anterior</small>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card kpi-card">
            <div class="card-body">
                <h6 class="card-title text-muted">Promedio Tarifa</h6>
                <h2 class="card-value" id="avg-fare">$0.00</h2>
                <small class="text-muted">Por viaje</small>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card kpi-card">
            <div class="card-body">
                <h6 class="card-title text-muted">Distancia Promedio</h6>
                <h2 class="card-value" id="avg-distance">0 km</h2>
                <small class="text-muted">Por viaje</small>
            </div>
        </div>
    </div>
</div>

<!-- Acciones rápidas -->
<div class="row mb-4">
    <div class="col-12">
        <h5 class="mb-3">Acciones Rápidas</h5>
        <div class="button-group">
            <a href="/trips/create" class="btn btn-primary btn-lg">
                <i class="bi bi-plus-circle"></i> Registrar Viaje
            </a>
            <a href="/trips/list" class="btn btn-outline-primary btn-lg">
                <i class="bi bi-list"></i> Ver Viajes
            </a>
            <a href="/trips/filter" class="btn btn-outline-primary btn-lg">
                <i class="bi bi-funnel"></i> Filtrar Viajes
            </a>
            <a href="/reports/statistics" class="btn btn-outline-primary btn-lg">
                <i class="bi bi-graph-up"></i> Estadísticas
            </a>
        </div>
    </div>
</div>

<!-- Tabla de viajes recientes -->
<div class="row">
    <div class="col-12">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0">Viajes Recientes</h5>
            </div>
            <div class="card-body">
                <table class="table table-hover" id="recent-trips-table">
                    <thead>
                        <tr>
                            <th>ID Viaje</th>
                            <th>Fecha y Hora</th>
                            <th>Origen</th>
                            <th>Destino</th>
                            <th>Tarifa</th>
                            <th>Tipo Pago</th>
                            <th>Acción</th>
                        </tr>
                    </thead>
                    <tbody id="recent-trips-body">
                        <tr>
                            <td colspan="7" class="text-center text-muted">Cargando viajes...</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</div>

<script src="{{ url_for('static', path='js/dashboard.js') }}"></script>
{% endblock %}
```

### 11.4 Listado de Viajes

**Archivo:** `templates/trips/list.html`

```html
{% extends "base.html" %}

{% block title %}Viajes - TaxiFlow{% endblock %}

{% block content %}
<div class="page-header mb-4">
    <div class="row align-items-center">
        <div class="col">
            <h1>Gestión de Viajes</h1>
        </div>
        <div class="col-auto">
            <a href="/trips/create" class="btn btn-primary">
                <i class="bi bi-plus-circle"></i> Nuevo Viaje
            </a>
        </div>
    </div>
</div>

<!-- Controles -->
<div class="card mb-4">
    <div class="card-body">
        <div class="row g-3">
            <div class="col-md-3">
                <input type="text" class="form-control" id="search-input" placeholder="Buscar viaje...">
            </div>
            <div class="col-md-3">
                <select class="form-select" id="sort-select">
                    <option value="pickup_datetime-DESC">Más Recientes Primero</option>
                    <option value="pickup_datetime-ASC">Más Antiguos Primero</option>
                    <option value="total_amount-DESC">Mayor Tarifa Primero</option>
                    <option value="total_amount-ASC">Menor Tarifa Primero</option>
                </select>
            </div>
            <div class="col-md-3">
                <select class="form-select" id="status-filter">
                    <option value="">Todos los Estados</option>
                    <option value="COMPLETED">Completados</option>
                    <option value="CANCELLED">Cancelados</option>
                    <option value="IN_PROGRESS">En Progreso</option>
                </select>
            </div>
            <div class="col-md-3">
                <a href="/trips/filter" class="btn btn-outline-secondary w-100">
                    <i class="bi bi-funnel"></i> Filtros Avanzados
                </a>
            </div>
        </div>
    </div>
</div>

<!-- Tabla de viajes -->
<div class="card">
    <div class="card-body">
        <table class="table table-hover table-responsive" id="trips-table">
            <thead>
                <tr>
                    <th>ID Viaje</th>
                    <th>Fecha y Hora</th>
                    <th>Origen</th>
                    <th>Destino</th>
                    <th>Distancia</th>
                    <th>Tarifa</th>
                    <th>Tipo Pago</th>
                    <th>Estado</th>
                    <th>Acción</th>
                </tr>
            </thead>
            <tbody id="trips-body">
                <tr>
                    <td colspan="9" class="text-center text-muted">Cargando viajes...</td>
                </tr>
            </tbody>
        </table>
        
        <!-- Paginación -->
        {% include "components/pagination.html" %}
    </div>
</div>

<script src="{{ url_for('static', path='js/trips-list.js') }}"></script>
{% endblock %}
```

### 11.5 Crear Viaje

**Archivo:** `templates/trips/create.html`

```html
{% extends "base.html" %}

{% block title %}Registrar Viaje - TaxiFlow{% endblock %}

{% block content %}
<div class="page-header mb-4">
    <h1>Registrar Nuevo Viaje</h1>
    <p class="text-muted">Complete el formulario para registrar un nuevo viaje</p>
</div>

<div class="row">
    <div class="col-lg-8">
        <form id="trip-form" action="/api/v1/trips" method="POST">
            <div class="card">
                <div class="card-body">
                    <!-- Información de recogida -->
                    <h5 class="mb-3">Información de Recogida</h5>
                    
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <label for="pickup_datetime" class="form-label">Fecha y Hora Recogida</label>
                            <input type="datetime-local" class="form-control" id="pickup_datetime" 
                                   name="pickup_datetime" required>
                        </div>
                        <div class="col-md-6">
                            <label for="pickup_location_id" class="form-label">Zona de Recogida</label>
                            <select class="form-select" id="pickup_location_id" 
                                    name="pickup_location_id" required>
                                <option value="">Seleccione zona...</option>
                                <option value="1">Newark Airport</option>
                                <option value="2">Manhattan</option>
                                <option value="3">Queens</option>
                            </select>
                        </div>
                    </div>
                    
                    <!-- Información de destino -->
                    <h5 class="mb-3 mt-4">Información de Destino</h5>
                    
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <label for="dropoff_datetime" class="form-label">Fecha y Hora Destino</label>
                            <input type="datetime-local" class="form-control" id="dropoff_datetime" 
                                   name="dropoff_datetime" required>
                        </div>
                        <div class="col-md-6">
                            <label for="dropoff_location_id" class="form-label">Zona de Destino</label>
                            <select class="form-select" id="dropoff_location_id" 
                                    name="dropoff_location_id" required>
                                <option value="">Seleccione zona...</option>
                                <option value="1">Newark Airport</option>
                                <option value="2">Manhattan</option>
                                <option value="3">Queens</option>
                            </select>
                        </div>
                    </div>
                    
                    <!-- Información del viaje -->
                    <h5 class="mb-3 mt-4">Información del Viaje</h5>
                    
                    <div class="row mb-3">
                        <div class="col-md-4">
                            <label for="trip_distance" class="form-label">Distancia (km)</label>
                            <input type="number" step="0.01" class="form-control" id="trip_distance" 
                                   name="trip_distance" required>
                        </div>
                        <div class="col-md-4">
                            <label for="passenger_count" class="form-label">Cantidad Pasajeros</label>
                            <input type="number" min="1" class="form-control" id="passenger_count" 
                                   name="passenger_count" required>
                        </div>
                        <div class="col-md-4">
                            <label for="rate_code" class="form-label">Código Tarifa</label>
                            <select class="form-select" id="rate_code" name="rate_code">
                                <option value="1">Tarifa Normal</option>
                                <option value="2">Tarifa Especial</option>
                            </select>
                        </div>
                    </div>
                    
                    <!-- Información financiera -->
                    <h5 class="mb-3 mt-4">Información Financiera</h5>
                    
                    <div class="row mb-3">
                        <div class="col-md-4">
                            <label for="fare_amount" class="form-label">Tarifa Base ($)</label>
                            <input type="number" step="0.01" class="form-control" id="fare_amount" 
                                   name="fare_amount" required>
                        </div>
                        <div class="col-md-4">
                            <label for="extra_amount" class="form-label">Extra ($)</label>
                            <input type="number" step="0.01" class="form-control" id="extra_amount" 
                                   name="extra_amount" value="0">
                        </div>
                        <div class="col-md-4">
                            <label for="tip_amount" class="form-label">Propina ($)</label>
                            <input type="number" step="0.01" class="form-control" id="tip_amount" 
                                   name="tip_amount" value="0">
                        </div>
                    </div>
                    
                    <div class="row mb-3">
                        <div class="col-md-4">
                            <label for="mta_tax" class="form-label">Impuesto MTA ($)</label>
                            <input type="number" step="0.01" class="form-control" id="mta_tax" 
                                   name="mta_tax" value="0">
                        </div>
                        <div class="col-md-4">
                            <label for="congestion_surcharge" class="form-label">Recargo Congestión ($)</label>
                            <input type="number" step="0.01" class="form-control" id="congestion_surcharge" 
                                   name="congestion_surcharge" value="0">
                        </div>
                        <div class="col-md-4">
                            <label for="total_amount" class="form-label">Monto Total ($)</label>
                            <input type="number" step="0.01" class="form-control" id="total_amount" 
                                   name="total_amount" required readonly>
                        </div>
                    </div>
                    
                    <!-- Tipo de pago -->
                    <div class="row mb-3">
                        <div class="col-md-6">
                            <label for="payment_type_id" class="form-label">Modalidad de Pago</label>
                            <select class="form-select" id="payment_type_id" name="payment_type_id" required>
                                <option value="">Seleccione tipo pago...</option>
                                <option value="1">Tarjeta de Crédito</option>
                                <option value="2">Efectivo</option>
                                <option value="3">Sin Cargo</option>
                            </select>
                        </div>
                        <div class="col-md-6">
                            <label for="vendor_id" class="form-label">Proveedor</label>
                            <select class="form-select" id="vendor_id" name="vendor_id" required>
                                <option value="">Seleccione proveedor...</option>
                                <option value="1">Creative Mobile Technologies</option>
                                <option value="2">VeriFone Transportation Solutions</option>
                            </select>
                        </div>
                    </div>
                </div>
            </div>
            
            <!-- Botones de acción -->
            <div class="card mt-3">
                <div class="card-body">
                    <button type="submit" class="btn btn-primary btn-lg">
                        <i class="bi bi-check-circle"></i> Registrar Viaje
                    </button>
                    <a href="/trips/list" class="btn btn-outline-secondary btn-lg">
                        <i class="bi bi-x-circle"></i> Cancelar
                    </a>
                </div>
            </div>
        </form>
    </div>
    
    <!-- Panel de previsualización -->
    <div class="col-lg-4">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0">Previsualización</h5>
            </div>
            <div class="card-body">
                <div id="preview-content" class="text-muted">
                    <p>Complete el formulario para ver una previsualización</p>
                </div>
            </div>
        </div>
    </div>
</div>

<script src="{{ url_for('static', path='js/trips-form.js') }}"></script>
{% endblock %}
```

### 11.6 Filtrado Avanzado

**Archivo:** `templates/trips/filter.html`

```html
{% extends "base.html" %}

{% block title %}Filtrar Viajes - TaxiFlow{% endblock %}

{% block content %}
<div class="page-header mb-4">
    <h1>Búsqueda Avanzada de Viajes</h1>
    <p class="text-muted">Aplique múltiples criterios de filtrado</p>
</div>

<div class="row">
    <div class="col-lg-3">
        <!-- Formulario de filtros -->
        <div class="card sticky-top" style="top: 20px;">
            <div class="card-header">
                <h5 class="mb-0">Filtros</h5>
            </div>
            <div class="card-body">
                <form id="filter-form">
                    <!-- Rango de fechas -->
                    <div class="mb-3">
                        <label class="form-label"><strong>Fecha de Recogida</strong></label>
                        <input type="date" class="form-control" id="filter-pickup-start" 
                               name="pickup_datetime_start" placeholder="Desde">
                        <input type="date" class="form-control mt-2" id="filter-pickup-end" 
                               name="pickup_datetime_end" placeholder="Hasta">
                    </div>
                    
                    <hr>
                    
                    <!-- Zonas -->
                    <div class="mb-3">
                        <label class="form-label"><strong>Zona de Recogida</strong></label>
                        <select class="form-select" id="filter-pickup-zone" name="pickup_location_id">
                            <option value="">Todas las zonas</option>
                            <option value="1">Newark Airport</option>
                            <option value="2">Manhattan</option>
                            <option value="3">Queens</option>
                        </select>
                    </div>
                    
                    <div class="mb-3">
                        <label class="form-label"><strong>Zona de Destino</strong></label>
                        <select class="form-select" id="filter-dropoff-zone" name="dropoff_location_id">
                            <option value="">Todas las zonas</option>
                            <option value="1">Newark Airport</option>
                            <option value="2">Manhattan</option>
                            <option value="3">Queens</option>
                        </select>
                    </div>
                    
                    <hr>
                    
                    <!-- Tipos de pago y tarifa -->
                    <div class="mb-3">
                        <label class="form-label"><strong>Modalidad de Pago</strong></label>
                        <select class="form-select" id="filter-payment-type" name="payment_type_id">
                            <option value="">Todos</option>
                            <option value="1">Tarjeta de Crédito</option>
                            <option value="2">Efectivo</option>
                            <option value="3">Sin Cargo</option>
                        </select>
                    </div>
                    
                    <div class="mb-3">
                        <label class="form-label"><strong>Tipo de Tarifa</strong></label>
                        <select class="form-select" id="filter-rate-code" name="rate_code">
                            <option value="">Todas</option>
                            <option value="1">Tarifa Normal</option>
                            <option value="2">Tarifa Especial</option>
                        </select>
                    </div>
                    
                    <hr>
                    
                    <!-- Rango de distancia -->
                    <div class="mb-3">
                        <label class="form-label"><strong>Distancia (km)</strong></label>
                        <input type="number" step="0.1" class="form-control" id="filter-distance-min" 
                               name="trip_distance_min" placeholder="Mínimo">
                        <input type="number" step="0.1" class="form-control mt-2" id="filter-distance-max" 
                               name="trip_distance_max" placeholder="Máximo">
                    </div>
                    
                    <hr>
                    
                    <!-- Botones -->
                    <button type="submit" class="btn btn-primary w-100 mb-2">
                        <i class="bi bi-search"></i> Aplicar Filtros
                    </button>
                    <button type="reset" class="btn btn-outline-secondary w-100">
                        <i class="bi bi-arrow-clockwise"></i> Limpiar
                    </button>
                </form>
            </div>
        </div>
    </div>
    
    <div class="col-lg-9">
        <!-- Resultados -->
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0">Resultados</h5>
            </div>
            <div class="card-body">
                <div id="results-info" class="alert alert-info mb-3" style="display: none;">
                    Se encontraron <strong id="results-count">0</strong> viajes
                </div>
                
                <table class="table table-hover table-responsive" id="filter-results-table">
                    <thead>
                        <tr>
                            <th>ID Viaje</th>
                            <th>Fecha</th>
                            <th>Origen</th>
                            <th>Destino</th>
                            <th>Distancia</th>
                            <th>Tarifa</th>
                            <th>Pago</th>
                            <th>Acción</th>
                        </tr>
                    </thead>
                    <tbody id="filter-results-body">
                        <tr>
                            <td colspan="8" class="text-center text-muted">
                                Ingrese criterios de búsqueda y presione "Aplicar Filtros"
                            </td>
                        </tr>
                    </tbody>
                </table>
                
                <!-- Paginación -->
                {% include "components/pagination.html" %}
            </div>
        </div>
    </div>
</div>

<script src="{{ url_for('static', path='js/trips-filter.js') }}"></script>
{% endblock %}
```

### 11.7 Estadísticas y Dashboard

**Archivo:** `templates/reports/statistics.html`

```html
{% extends "base.html" %}

{% block title %}Estadísticas - TaxiFlow{% endblock %}

{% block content %}
<div class="page-header mb-4">
    <div class="row align-items-center">
        <div class="col">
            <h1>Estadísticas Operacionales</h1>
        </div>
        <div class="col-auto">
            <div class="input-group">
                <input type="date" class="form-control" id="stats-start-date">
                <input type="date" class="form-control" id="stats-end-date">
                <button class="btn btn-primary" id="load-stats-btn">Cargar</button>
            </div>
        </div>
    </div>
</div>

<!-- KPIs -->
<div class="row mb-4">
    <div class="col-md-3">
        <div class="card kpi-card">
            <div class="card-body">
                <h6 class="card-title text-muted">Total de Viajes</h6>
                <h2 class="card-value" id="stat-total-trips">0</h2>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card kpi-card">
            <div class="card-body">
                <h6 class="card-title text-muted">Ingresos Totales</h6>
                <h2 class="card-value" id="stat-total-revenue">$0.00</h2>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card kpi-card">
            <div class="card-body">
                <h6 class="card-title text-muted">Promedio Tarifa</h6>
                <h2 class="card-value" id="stat-avg-fare">$0.00</h2>
            </div>
        </div>
    </div>
    
    <div class="col-md-3">
        <div class="card kpi-card">
            <div class="card-body">
                <h6 class="card-title text-muted">Promedio Distancia</h6>
                <h2 class="card-value" id="stat-avg-distance">0 km</h2>
            </div>
        </div>
    </div>
</div>

<!-- Gráficos -->
<div class="row mb-4">
    <div class="col-lg-6">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0">Viajes por Hora del Día</h5>
            </div>
            <div class="card-body">
                <canvas id="chart-trips-by-hour"></canvas>
            </div>
        </div>
    </div>
    
    <div class="col-lg-6">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0">Distribución por Tipo de Pago</h5>
            </div>
            <div class="card-body">
                <canvas id="chart-payment-distribution"></canvas>
            </div>
        </div>
    </div>
</div>

<div class="row">
    <div class="col-12">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0">Top 10 Zonas más Concurridas</h5>
            </div>
            <div class="card-body">
                <canvas id="chart-top-zones"></canvas>
            </div>
        </div>
    </div>
</div>

<!-- Tabla de resumen -->
<div class="row mt-4">
    <div class="col-12">
        <div class="card">
            <div class="card-header">
                <h5 class="mb-0">Resumen por Zona</h5>
            </div>
            <div class="card-body">
                <table class="table table-striped" id="zones-summary-table">
                    <thead>
                        <tr>
                            <th>Zona</th>
                            <th>Recogidas</th>
                            <th>Entregas</th>
                            <th>Tarifa Promedio</th>
                            <th>Ingresos</th>
                        </tr>
                    </thead>
                    <tbody id="zones-summary-body">
                        <tr>
                            <td colspan="5" class="text-center text-muted">Cargando datos...</td>
                        </tr>
                    </tbody>
                </table>
            </div>
        </div>
    </div>
</div>

<script src="{{ url_for('static', path='js/statistics.js') }}"></script>
{% endblock %}
```

---

## 12. ARCHIVOS ESTÁTICOS (CSS y JavaScript)

### 12.1 CSS Principal

**Archivo:** `static/css/main.css`

```css
:root {
    --primary-color: #0d6efd;
    --secondary-color: #6c757d;
    --success-color: #198754;
    --danger-color: #dc3545;
    --warning-color: #ffc107;
    --info-color: #0dcaf0;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

body {
    background-color: #f5f7fa;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    color: #212529;
}

/* Navbar */
.navbar {
    background: linear-gradient(135deg, var(--primary-color) 0%, #0b5ed7 100%);
    box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.navbar-brand {
    font-weight: bold;
    font-size: 1.5rem;
}

/* Sidebar */
.sidebar {
    background-color: #fff;
    border-right: 1px solid #dee2e6;
    min-height: 100vh;
    padding: 20px;
}

.sidebar-menu {
    list-style: none;
}

.sidebar-menu li {
    margin: 10px 0;
}

.sidebar-menu a {
    display: flex;
    align-items: center;
    padding: 10px 15px;
    color: #495057;
    text-decoration: none;
    border-radius: 5px;
    transition: all 0.3s ease;
}

.sidebar-menu a:hover {
    background-color: #f8f9fa;
    color: var(--primary-color);
}

.sidebar-menu a.active {
    background-color: #e7f1ff;
    color: var(--primary-color);
    border-left: 4px solid var(--primary-color);
}

/* Main content */
main {
    padding: 30px 20px;
}

.page-header {
    margin-bottom: 30px;
}

.page-header h1 {
    font-weight: bold;
    color: #212529;
    margin-bottom: 5px;
}

/* Cards */
.card {
    border: none;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
    border-radius: 8px;
    transition: all 0.3s ease;
}

.card:hover {
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.card-header {
    background-color: #f8f9fa;
    border-bottom: 1px solid #dee2e6;
    border-radius: 8px 8px 0 0;
    padding: 1.5rem;
}

/* KPI Cards */
.kpi-card {
    background: linear-gradient(135deg, #f8f9fa 0%, #fff 100%);
    border-top: 3px solid var(--primary-color);
}

.kpi-card .card-value {
    color: var(--primary-color);
    font-weight: bold;
    margin: 15px 0;
}

/* Botones */
.btn {
    border-radius: 5px;
    font-weight: 500;
    transition: all 0.3s ease;
}

.btn-primary {
    background-color: var(--primary-color);
    border-color: var(--primary-color);
}

.btn-primary:hover {
    background-color: #0b5ed7;
    border-color: #0b5ed7;
    box-shadow: 0 4px 8px rgba(13, 110, 253, 0.3);
}

/* Tablas */
.table {
    margin-bottom: 0;
}

.table thead th {
    background-color: #f8f9fa;
    border-bottom: 2px solid #dee2e6;
    font-weight: 600;
    color: #495057;
}

.table tbody tr:hover {
    background-color: #f8f9fa;
}

/* Formularios */
.form-control,
.form-select {
    border-radius: 5px;
    border: 1px solid #dee2e6;
    padding: 10px 15px;
    transition: all 0.3s ease;
}

.form-control:focus,
.form-select:focus {
    border-color: var(--primary-color);
    box-shadow: 0 0 0 0.2rem rgba(13, 110, 253, 0.25);
}

.form-label {
    font-weight: 500;
    color: #212529;
    margin-bottom: 8px;
}

/* Alertas */
.alert {
    border-radius: 5px;
    border: none;
}

/* Footer */
footer {
    background-color: #fff;
    border-top: 1px solid #dee2e6;
    padding: 20px;
    text-align: center;
    color: #6c757d;
    margin-top: 40px;
}

/* Responsive */
@media (max-width: 768px) {
    .sidebar {
        display: none;
    }
    
    main {
        padding: 20px 10px;
    }
    
    .kpi-card .card-value {
        font-size: 1.5rem;
    }
}
```

### 12.2 CSS de Login

**Archivo:** `static/css/login.css`

```css
.login-page {
    background: linear-gradient(135deg, #0d6efd 0%, #0b5ed7 100%);
    min-height: 100vh;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.login-container {
    width: 100%;
    max-width: 400px;
    padding: 20px;
}

.login-card {
    background: white;
    border-radius: 12px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2);
    overflow: hidden;
}

.login-header {
    background: linear-gradient(135deg, #0d6efd 0%, #0b5ed7 100%);
    color: white;
    padding: 40px 30px;
    text-align: center;
}

.login-header h1 {
    font-size: 2.5rem;
    font-weight: bold;
    margin-bottom: 10px;
}

.login-header p {
    font-size: 0.9rem;
    opacity: 0.9;
}

.login-card form {
    padding: 40px 30px;
}

.form-control {
    border-radius: 5px;
    border: 1px solid #dee2e6;
    padding: 12px 15px;
    font-size: 1rem;
    margin-bottom: 15px;
}

.form-control:focus {
    border-color: #0d6efd;
    box-shadow: 0 0 0 0.2rem rgba(13, 110, 253, 0.25);
}

.btn-primary {
    background-color: #0d6efd;
    border-color: #0d6efd;
    color: white;
    font-weight: 500;
    padding: 12px;
    border-radius: 5px;
    cursor: pointer;
    transition: all 0.3s ease;
}

.btn-primary:hover {
    background-color: #0b5ed7;
}

.login-footer {
    text-align: center;
    padding: 20px 30px;
    background-color: #f8f9fa;
    border-top: 1px solid #dee2e6;
}

.alert-danger {
    margin-bottom: 20px;
}
```

### 12.3 JavaScript de Autenticación

**Archivo:** `static/js/auth.js`

```javascript
document.getElementById('loginForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    const errorDiv = document.getElementById('error-message');
    
    try {
        const response = await fetch('/api/v1/auth/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });
        
        if (response.ok) {
            const data = await response.json();
            localStorage.setItem('access_token', data.access_token);
            localStorage.setItem('username', data.username);
            localStorage.setItem('role', data.role_name);
            window.location.href = '/dashboard';
        } else {
            errorDiv.style.display = 'block';
            errorDiv.textContent = 'Credenciales inválidas. Por favor intente nuevamente.';
        }
    } catch (error) {
        errorDiv.style.display = 'block';
        errorDiv.textContent = 'Error al conectar con el servidor.';
    }
});

// Función para obtener token JWT
function getToken() {
    return localStorage.getItem('access_token');
}

// Función para realizar requests autenticados
async function fetchWithAuth(url, options = {}) {
    const token = getToken();
    const headers = {
        ...options.headers,
        'Authorization': `Bearer ${token}`
    };
    
    return fetch(url, { ...options, headers });
}

// Función para logout
function logout() {
    localStorage.removeItem('access_token');
    localStorage.removeItem('username');
    localStorage.removeItem('role');
    window.location.href = '/login';
}
```

### 12.4 JavaScript del Dashboard

**Archivo:** `static/js/dashboard.js`

```javascript
document.addEventListener('DOMContentLoaded', async () => {
    // Cargar estadísticas principales
    await loadStatistics();
    // Cargar viajes recientes
    await loadRecentTrips();
});

async function loadStatistics() {
    try {
        const response = await fetchWithAuth('/api/v1/statistics/trips');
        const data = await response.json();
        
        document.getElementById('total-trips').textContent = data.kpi.total_trips;
        document.getElementById('total-revenue').textContent = 
            '$' + parseFloat(data.kpi.total_revenue).toFixed(2);
        document.getElementById('avg-fare').textContent = 
            '$' + parseFloat(data.kpi.avg_fare_amount).toFixed(2);
        document.getElementById('avg-distance').textContent = 
            parseFloat(data.kpi.avg_trip_distance).toFixed(2) + ' km';
    } catch (error) {
        console.error('Error loading statistics:', error);
    }
}

async function loadRecentTrips() {
    try {
        const response = await fetchWithAuth('/api/v1/trips?page=1&page_size=10');
        const data = await response.json();
        
        const tbody = document.getElementById('recent-trips-body');
        tbody.innerHTML = '';
        
        if (data.data && data.data.length > 0) {
            data.data.forEach(trip => {
                const row = `
                    <tr>
                        <td>${trip.trip_id}</td>
                        <td>${new Date(trip.pickup_datetime).toLocaleString()}</td>
                        <td>${trip.pickup_zone_name}</td>
                        <td>${trip.dropoff_zone_name}</td>
                        <td>$${parseFloat(trip.fare_amount).toFixed(2)}</td>
                        <td>${trip.payment_type_name}</td>
                        <td>
                            <a href="/trips/${trip.trip_id}" class="btn btn-sm btn-primary">
                                Ver
                            </a>
                        </td>
                    </tr>
                `;
                tbody.innerHTML += row;
            });
        } else {
            tbody.innerHTML = '<tr><td colspan="7" class="text-center">No hay viajes registrados</td></tr>';
        }
    } catch (error) {
        console.error('Error loading recent trips:', error);
    }
}
```

### 12.5 JavaScript de Estadísticas con Chart.js

**Archivo:** `static/js/statistics.js`

```javascript
let chartInstances = {};

document.addEventListener('DOMContentLoaded', async () => {
    setDefaultDates();
    await loadStatistics();
    
    document.getElementById('load-stats-btn').addEventListener('click', loadStatistics);
});

function setDefaultDates() {
    const today = new Date();
    const lastMonth = new Date(today.getFullYear(), today.getMonth() - 1, today.getDate());
    
    document.getElementById('stats-start-date').value = lastMonth.toISOString().split('T')[0];
    document.getElementById('stats-end-date').value = today.toISOString().split('T')[0];
}

async function loadStatistics() {
    const startDate = document.getElementById('stats-start-date').value;
    const endDate = document.getElementById('stats-end-date').value;
    
    try {
        const params = new URLSearchParams();
        if (startDate) params.append('start_date', startDate);
        if (endDate) params.append('end_date', endDate);
        
        const response = await fetchWithAuth(`/api/v1/statistics/trips?${params}`);
        const data = await response.json();
        
        // Actualizar KPIs
        document.getElementById('stat-total-trips').textContent = data.kpi.total_trips;
        document.getElementById('stat-total-revenue').textContent = 
            '$' + parseFloat(data.kpi.total_revenue).toFixed(2);
        document.getElementById('stat-avg-fare').textContent = 
            '$' + parseFloat(data.kpi.avg_fare_amount).toFixed(2);
        document.getElementById('stat-avg-distance').textContent = 
            parseFloat(data.kpi.avg_trip_distance).toFixed(2) + ' km';
        
        // Actualizar gráficos
        updateTripsByHourChart(data.trips_by_hour);
        updatePaymentDistributionChart(data.payment_distribution);
        updateTopZonesChart(data.top_zones);
        
    } catch (error) {
        console.error('Error loading statistics:', error);
    }
}

function updateTripsByHourChart(data) {
    const ctx = document.getElementById('chart-trips-by-hour').getContext('2d');
    
    if (chartInstances.tripsPerHour) {
        chartInstances.tripsPerHour.destroy();
    }
    
    chartInstances.tripsPerHour = new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.map(d => `${d.hour}:00`),
            datasets: [{
                label: 'Viajes por Hora',
                data: data.map(d => d.count),
                borderColor: '#0d6efd',
                backgroundColor: 'rgba(13, 110, 253, 0.1)',
                tension: 0.4,
                fill: true
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}

function updatePaymentDistributionChart(data) {
    const ctx = document.getElementById('chart-payment-distribution').getContext('2d');
    
    if (chartInstances.paymentDist) {
        chartInstances.paymentDist.destroy();
    }
    
    chartInstances.paymentDist = new Chart(ctx, {
        type: 'pie',
        data: {
            labels: data.map(d => d.payment_type),
            datasets: [{
                data: data.map(d => d.count),
                backgroundColor: [
                    '#0d6efd',
                    '#6c757d',
                    '#198754',
                    '#dc3545',
                    '#ffc107'
                ]
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: 'right'
                }
            }
        }
    });
}

function updateTopZonesChart(data) {
    const ctx = document.getElementById('chart-top-zones').getContext('2d');
    
    if (chartInstances.topZones) {
        chartInstances.topZones.destroy();
    }
    
    chartInstances.topZones = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(d => d.zone_name),
            datasets: [{
                label: 'Cantidad de Viajes',
                data: data.map(d => d.pickup_count),
                backgroundColor: '#0d6efd'
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    display: true
                }
            },
            scales: {
                y: {
                    beginAtZero: true
                }
            }
        }
    });
}
```

---

## 13. CONFIGURACIÓN DE DOCKER

### 13.1 Dockerfile

**Archivo:** `docker/Dockerfile`

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copiar requirements
COPY requirements.txt .

# Instalar dependencias Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY . .

# Exponer puerto
EXPOSE 8000

# Comando para iniciar
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 13.2 Docker Compose

**Archivo:** `docker-compose.yml`

```yaml
version: '3.8'

services:
  # Base de datos PostgreSQL
  db:
    image: postgres:15-alpine
    container_name: taxiflow-db
    environment:
      POSTGRES_USER: admin1
      POSTGRES_PASSWORD: password
      POSTGRES_DB: taxiflow
      POSTGRES_INITDB_ARGS: "-c max_connections=100"
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./sql/init.sql:/docker-entrypoint-initdb.d/01-init.sql
      - ./sql/seed.sql:/docker-entrypoint-initdb.d/02-seed.sql
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U admin1 -d taxiflow"]
      interval: 10s
      timeout: 5s
      retries: 5

  # Aplicación FastAPI
  app:
    build:
      context: .
      dockerfile: docker/Dockerfile
    container_name: taxiflow-app
    environment:
      DATABASE_URL: postgresql://admin1:password@db:5432/taxiflow
      DEBUG: "True"
      SECRET_KEY: "your-secret-key-change-in-production"
    ports:
      - "8000:8000"
    depends_on:
      db:
        condition: service_healthy
    volumes:
      - .:/app
    command: uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

volumes:
  postgres_data:
```

---

## 14. COMPONENTES REUTILIZABLES

### 14.1 Navbar

**Archivo:** `templates/components/navbar.html`

```html
<nav class="navbar navbar-expand-lg navbar-dark">
    <div class="container-fluid">
        <a class="navbar-brand" href="/dashboard">
            <i class="bi bi-taxi-front"></i> TaxiFlow
        </a>
        
        <button class="navbar-toggler" type="button" data-bs-toggle="collapse" 
                data-bs-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" 
                aria-label="Toggle navigation">
            <span class="navbar-toggler-icon"></span>
        </button>
        
        <div class="collapse navbar-collapse" id="navbarNav">
            <ul class="navbar-nav ms-auto">
                <li class="nav-item">
                    <span class="nav-link">
                        Bienvenido, <strong id="current-username"></strong>
                    </span>
                </li>
                <li class="nav-item dropdown">
                    <a class="nav-link dropdown-toggle" href="#" id="userDropdown" 
                       role="button" data-bs-toggle="dropdown" aria-expanded="false">
                        <i class="bi bi-person-circle"></i> Perfil
                    </a>
                    <ul class="dropdown-menu dropdown-menu-end" aria-labelledby="userDropdown">
                        <li><a class="dropdown-item" href="/profile">Mi Perfil</a></li>
                        <li><hr class="dropdown-divider"></li>
                        <li><a class="dropdown-item" href="#" onclick="logout()">Cerrar Sesión</a></li>
                    </ul>
                </li>
            </ul>
        </div>
    </div>
</nav>

<script>
    document.addEventListener('DOMContentLoaded', () => {
        const username = localStorage.getItem('username');
        if (username) {
            document.getElementById('current-username').textContent = username;
        }
    });
</script>
```

### 14.2 Sidebar

**Archivo:** `templates/components/sidebar.html`

```html
<nav class="col-md-3 col-lg-2 d-md-block sidebar">
    <div class="position-sticky">
        <ul class="sidebar-menu">
            <li><a href="/dashboard" class="sidebar-link active"><i class="bi bi-speedometer2"></i> Dashboard</a></li>
            <li><span class="sidebar-title">Gestión de Viajes</span></li>
            <li><a href="/trips/create" class="sidebar-link"><i class="bi bi-plus-circle"></i> Registrar Viaje</a></li>
            <li><a href="/trips/list" class="sidebar-link"><i class="bi bi-list"></i> Ver Viajes</a></li>
            <li><a href="/trips/filter" class="sidebar-link"><i class="bi bi-funnel"></i> Filtrar Viajes</a></li>
            <li><span class="sidebar-title">Reportes</span></li>
            <li><a href="/reports/statistics" class="sidebar-link"><i class="bi bi-graph-up"></i> Estadísticas</a></li>
            <li><span class="sidebar-title">Administración</span></li>
            <li><a href="/admin/users" class="sidebar-link"><i class="bi bi-people"></i> Usuarios</a></li>
        </ul>
    </div>
</nav>
```

### 14.3 Alertas

**Archivo:** `templates/components/alerts.html`

```html
<div id="alerts-container"></div>

<script>
    function showAlert(type, message, duration = 5000) {
        const container = document.getElementById('alerts-container');
        const alertId = 'alert-' + Date.now();
        
        const alertHTML = `
            <div class="alert alert-${type} alert-dismissible fade show" role="alert" id="${alertId}">
                ${message}
                <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
            </div>
        `;
        
        container.innerHTML += alertHTML;
        
        if (duration > 0) {
            setTimeout(() => {
                const element = document.getElementById(alertId);
                if (element) element.remove();
            }, duration);
        }
    }
</script>
```

---

## 15. PRUEBAS Y DOCUMENTACIÓN

### 15.1 Tests Unitarios

**Archivo:** `tests/test_auth.py`

```python
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.session import get_db
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Setup de BD de prueba
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture
def test_user_credentials():
    return {
        "username": "testuser",
        "password": "testpassword123"
    }

def test_login_invalid_credentials():
    response = client.post(
        "/api/v1/auth/login",
        json={"username": "invalid", "password": "invalid"}
    )
    assert response.status_code == 401

def test_get_current_user_without_token():
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 403
```

### 15.2 README

**Archivo:** `README.md`

```markdown
# TaxiFlow - Sistema de Gestión Operacional de Viajes en Taxi

## 📋 Descripción

TaxiFlow es un sistema web para gestionar y analizar información operacional de viajes de taxi, basado en el dataset "2021 Yellow Taxi Trip Data".

## 🚀 Inicio Rápido

### Requisitos
- Docker y Docker Compose
- Python 3.11+ (para desarrollo local)
- PostgreSQL 15+ (si ejecuta sin Docker)

### Con Docker (Recomendado)

```bash
# Clonar repositorio
git clone <repo-url>
cd TaxiFlow

# Levantar servicios
docker-compose up -d

# La aplicación estará en: http://localhost:8000
```

### Sin Docker

```bash
# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env

# Ejecutar migrations
alembic upgrade head

# Iniciar servidor
python -m uvicorn app.main:app --reload
```

## 📚 Documentación de API

La documentación interactiva está disponible en:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🔐 Credenciales de Prueba

```
Usuario: admin
Contraseña: admin123

Usuario: operator1
Contraseña: operator123

Usuario: analyst1
Contraseña: analyst123
```

## 📁 Estructura del Proyecto

```
TaxiFlow/
├── app/
│   ├── api/              # Endpoints FastAPI
│   ├── crud/             # Operaciones de BD
│   ├── models/           # Modelos SQLAlchemy
│   ├── schemas/          # Schemas Pydantic
│   ├── services/         # Lógica de negocio
│   ├── core/             # Seguridad y dependencias
│   └── db/               # Configuración de BD
├── templates/            # Templates Jinja2
├── static/              # Archivos estáticos (CSS, JS)
├── docker/              # Configuración Docker
├── sql/                 # Scripts SQL
└── tests/               # Tests unitarios
```

## 🔧 Características Implementadas (25%)

- ✅ CU16: Iniciar sesión (Autenticación JWT)
- ✅ CU01: Registrar viaje
- ✅ CU02: Consultar viajes
- ✅ CU05: Filtrar viajes
- ✅ CU13: Generar estadísticas de viajes

## 📊 Próximas Fases

- CU06-CU09: Gestión de Pagos
- CU10-CU15: Reportería Avanzada
- CU17-CU19: Administración Completa

---

**Versión**: 0.1.0  
**Estado**: En Desarrollo  
**Licencia**: MIT
```

---

Este documento (PARTE 2) complementa el documento principal de especificaciones técnicas. Juntos proporcionan la guía completa de implementación del 25% de TaxiFlow.

