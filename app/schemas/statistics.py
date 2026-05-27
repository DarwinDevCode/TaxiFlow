from pydantic import BaseModel
from typing import List
from decimal import Decimal
from datetime import datetime

# ============ KPIs ============

class StatisticsKPI(BaseModel):
    """KPIs principales del sistema"""
    total_trips: int
    avg_trip_distance: Decimal
    avg_trip_duration_minutes: int
    avg_fare_amount: Decimal
    total_revenue: Decimal
    total_tips: Decimal

# ============ ANÁLISIS TEMPORAL ============

class TripsByHour(BaseModel):
    """Viajes agrupados por hora del día"""
    hour: int
    count: int

# ============ ANÁLISIS DE PAGOS ============

class DistributionByPaymentType(BaseModel):
    """Distribución de viajes por tipo de pago"""
    payment_type: str
    count: int
    percentage: Decimal

# ============ ANÁLISIS GEOGRÁFICO ============

class ZoneStats(BaseModel):
    """Estadísticas de zona"""
    zone_id: int
    zone_name: str
    pickup_count: int
    dropoff_count: int
    avg_fare: Decimal

# ============ RESPUESTA COMPLETA ============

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

