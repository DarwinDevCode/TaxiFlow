from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.trip import (
    TripCreate, TripResponse, TripFilter, TripDetailResponse, PaginatedResponse
)
from app.crud.trip import create_trip, get_trip, get_all_trips
from app.services.filter_service import filter_service
from app.core.dependencies import get_current_user
from app.models.user import User
from typing import Optional, List
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/trips", tags=["trips"])

# ============ CREAR VIAJE (CU01) ============

@router.post(
    "",
    response_model=dict,
    status_code=status.HTTP_201_CREATED
)
async def create_new_trip(
    trip_in: TripCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    CU01: Registrar viaje
    Crea un nuevo registro de viaje con validación.
    """
    try:
        trip = create_trip(db, trip_in)
        logger.info(f"Trip created by user {current_user.username}: {trip.trip_id}")
        return {
            "success": True,
            "message": f"Viaje registrado exitosamente (ID: {trip.trip_id})",
            "trip_id": trip.trip_id,
            "created_at": trip.created_at
        }
    except Exception as e:
        logger.error(f"Error creating trip: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error al crear viaje: {str(e)}"
        )

# ============ CONSULTAR TODOS LOS VIAJES (CU02) ============

@router.get("", response_model=dict)
async def get_all_trips_endpoint(
    page: int = Query(1, ge=1),
    page_size: int = Query(50, ge=1, le=500),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    CU02: Consultar viajes
    Obtiene lista paginada de todos los viajes.
    """
    try:
        trips, total = get_all_trips(db, page, page_size)
        
        # Convertir a response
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
        
        total_pages = (total + page_size - 1) // page_size
        
        logger.info(f"Retrieved {len(trips)} trips for user {current_user.username}")
        
        return {
            "success": True,
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": total_pages,
            "data": trip_responses
        }
    except Exception as e:
        logger.error(f"Error retrieving trips: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error al obtener viajes: {str(e)}"
        )

# ============ OBTENER VIAJE POR ID (CU02) ============

@router.get("/{trip_id}", response_model=dict)
async def get_trip_by_id(
    trip_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    CU02: Obtiene detalle de un viaje específico.
    """
    trip = get_trip(db, trip_id)
    if not trip:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Viaje no encontrado"
        )
    
    trip_detail = TripDetailResponse(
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
    )
    
    logger.info(f"Trip {trip_id} retrieved by user {current_user.username}")
    
    return {
        "success": True,
        "data": trip_detail
    }

# ============ FILTRAR VIAJES (CU05) ============

@router.post("/filter/search", response_model=dict)
async def filter_trips_endpoint(
    filter_params: TripFilter,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    CU05: Filtrar viajes
    Obtiene viajes filtrados según criterios especificados.
    """
    try:
        result = filter_service.filter_trips(db, filter_params)
        
        logger.info(f"Trips filtered for user {current_user.username}: {len(result.data)} results")
        
        return {
            "success": True,
            "total": result.total,
            "page": result.page,
            "page_size": result.page_size,
            "total_pages": result.total_pages,
            "data": result.data
        }
    except Exception as e:
        logger.error(f"Error filtering trips: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Error al filtrar viajes: {str(e)}"
        )

