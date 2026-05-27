from pydantic import BaseModel, validator
from typing import Optional
from datetime import datetime
from decimal import Decimal

# ============ CREAR VIAJE ============

class TripCreate(BaseModel):
    """Schema para crear un nuevo viaje"""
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
    
    @validator('passenger_count')
    def validate_passenger_count(cls, v):
        if v is not None and v < 0:
            raise ValueError('Passenger count no puede ser negativo')
        return v

# ============ RESPONSE VIAJE ============

class TripResponse(BaseModel):
    """Response básico de viaje"""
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
    """Response detallado con información relacionada"""
    vendor_name: Optional[str] = None
    pickup_zone_name: Optional[str] = None
    dropoff_zone_name: Optional[str] = None
    payment_type_name: Optional[str] = None
    status_name: Optional[str] = None
    duration_minutes: Optional[int] = None

# ============ FILTRADO ============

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

# ============ RESPUESTA PAGINADA ============

class PaginatedResponse(BaseModel):
    """Response paginada genérica"""
    total: int
    page: int
    page_size: int
    total_pages: int
    data: list

