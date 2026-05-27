from sqlalchemy.orm import Session, selectinload
from sqlalchemy import and_, or_, desc, asc, extract, func
from app.models.trip import Trip
from app.schemas.trip import TripCreate, TripFilter
from typing import List, Tuple, Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

# ============ OBTENER VIAJE ============

def get_trip(db: Session, trip_id: int) -> Optional[Trip]:
    """Obtiene un viaje por ID"""
    return db.query(Trip).options(
        selectinload(Trip.vendor),
        selectinload(Trip.pickup_zone),
        selectinload(Trip.dropoff_zone),
        selectinload(Trip.payment_type),
        selectinload(Trip.status)
    ).filter(Trip.trip_id == trip_id).first()

# ============ CREAR VIAJE ============

def create_trip(db: Session, trip_in: TripCreate) -> Trip:
    """Crea un nuevo viaje"""
    db_trip = Trip(**trip_in.dict())
    db.add(db_trip)
    db.commit()
    db.refresh(db_trip)
    logger.info(f"Trip created: {db_trip.trip_id}")
    return db_trip

# ============ OBTENER VIAJES FILTRADOS ============

def get_filtered_trips(
    db: Session, filter_params: TripFilter
) -> Tuple[List[Trip], int]:
    """
    Obtiene viajes filtrados con paginación.
    Retorna: (lista de viajes, total de registros)
    """
    query = db.query(Trip).options(
        selectinload(Trip.vendor),
        selectinload(Trip.pickup_zone),
        selectinload(Trip.dropoff_zone),
        selectinload(Trip.payment_type),
        selectinload(Trip.status)
    )
    
    # ============ APLICAR FILTROS ============
    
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
    
    # ============ CONTAR TOTAL ============
    
    total = query.count()
    
    # ============ ORDENAMIENTO ============
    
    order_column = getattr(Trip, filter_params.order_by, Trip.pickup_datetime)
    if filter_params.order_direction.upper() == "DESC":
        query = query.order_by(desc(order_column))
    else:
        query = query.order_by(asc(order_column))
    
    # ============ PAGINACIÓN ============
    
    offset = (filter_params.page - 1) * filter_params.page_size
    trips = query.offset(offset).limit(filter_params.page_size).all()
    
    logger.info(f"Retrieved {len(trips)} trips, total: {total}")
    return trips, total

# ============ OBTENER TODOS LOS VIAJES (CON PAGINACIÓN) ============

def get_all_trips(db: Session, page: int = 1, page_size: int = 50) -> Tuple[List[Trip], int]:
    """Obtiene todos los viajes con paginación básica"""
    query = db.query(Trip).options(
        selectinload(Trip.vendor),
        selectinload(Trip.pickup_zone),
        selectinload(Trip.dropoff_zone),
        selectinload(Trip.payment_type),
        selectinload(Trip.status)
    )
    
    total = query.count()
    offset = (page - 1) * page_size
    trips = query.order_by(desc(Trip.pickup_datetime)).offset(offset).limit(page_size).all()
    
    return trips, total

# ============ ACTUALIZAR VIAJE ============

def update_trip(db: Session, trip_id: int, trip_data: dict) -> Optional[Trip]:
    """Actualiza un viaje"""
    trip = get_trip(db, trip_id)
    if trip:
        for key, value in trip_data.items():
            if value is not None:
                setattr(trip, key, value)
        db.commit()
        db.refresh(trip)
        logger.info(f"Trip updated: {trip_id}")
    return trip

# ============ ELIMINAR VIAJE ============

def delete_trip(db: Session, trip_id: int) -> bool:
    """Elimina un viaje"""
    trip = get_trip(db, trip_id)
    if trip:
        db.delete(trip)
        db.commit()
        logger.info(f"Trip deleted: {trip_id}")
        return True
    return False

