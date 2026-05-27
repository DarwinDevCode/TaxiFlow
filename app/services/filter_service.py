from sqlalchemy.orm import Session
from app.crud.trip import get_filtered_trips
from app.schemas.trip import TripFilter, TripDetailResponse, PaginatedResponse
from typing import List
from decimal import Decimal
import logging

logger = logging.getLogger(__name__)

# ============ SERVICIO DE FILTRADO ============

class FilterService:
    """Servicio para gestionar filtrado avanzado de viajes"""
    
    @staticmethod
    def filter_trips(db: Session, filter_params: TripFilter) -> PaginatedResponse:
        """
        Filtra viajes según parámetros y retorna respuesta paginada.
        """
        trips, total = get_filtered_trips(db, filter_params)
        
        # ============ CONVERTIR A RESPUESTAS DETALLADAS ============
        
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
        
        # ============ CALCULAR PAGINACIÓN ============
        
        total_pages = (total + filter_params.page_size - 1) // filter_params.page_size
        
        logger.info(f"Filter applied: {len(trip_responses)} trips returned, total: {total}")
        
        return PaginatedResponse(
            total=total,
            page=filter_params.page,
            page_size=filter_params.page_size,
            total_pages=total_pages,
            data=trip_responses
        )

# ============ INSTANCIA SINGLETON ============

filter_service = FilterService()

