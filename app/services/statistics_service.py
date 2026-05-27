from sqlalchemy.orm import Session
from sqlalchemy import func, extract, desc
from app.models.trip import Trip
from app.models.taxi_zone import TaxiZone
from app.schemas.statistics import (
    StatisticsResponse, StatisticsKPI, TripsByHour,
    DistributionByPaymentType, ZoneStats
)
from typing import Optional, List
from datetime import datetime
from decimal import Decimal
import logging

logger = logging.getLogger(__name__)

# ============ SERVICIO DE ESTADÍSTICAS ============

class StatisticsService:
    """Servicio para generar estadísticas operacionales"""
    
    @staticmethod
    def generate_statistics(
        db: Session,
        start_date: Optional[datetime] = None,
        end_date: Optional[datetime] = None
    ) -> StatisticsResponse:
        """
        Genera estadísticas completas del sistema.
        """
        # ============ CONSTRUIR QUERY BASE ============
        
        query_base = db.query(Trip)
        if start_date:
            query_base = query_base.filter(Trip.pickup_datetime >= start_date)
        if end_date:
            query_base = query_base.filter(Trip.pickup_datetime <= end_date)
        
        # ============ CALCULAR KPIs ============
        
        kpi = StatisticsService._calculate_kpis(query_base)
        
        # ============ OBTENER DATOS AGREGADOS ============
        
        trips_by_hour = StatisticsService._get_trips_by_hour(query_base)
        payment_dist = StatisticsService._get_payment_distribution(query_base)
        top_zones = StatisticsService._get_top_zones(query_base)
        
        logger.info(f"Statistics generated for period: {start_date} to {end_date}")
        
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
        """Calcula KPIs principales"""
        result = query.with_entities(
            func.count(Trip.trip_id).label('total_trips'),
            func.avg(Trip.trip_distance).label('avg_distance'),
            func.avg(
                extract('epoch', Trip.dropoff_datetime - Trip.pickup_datetime) / 60
            ).label('avg_duration'),
            func.avg(Trip.fare_amount).label('avg_fare'),
            func.sum(Trip.total_amount).label('total_revenue'),
            func.sum(Trip.tip_amount).label('total_tips')
        ).first()
        
        return StatisticsKPI(
            total_trips=result.total_trips or 0,
            avg_trip_distance=Decimal(str(result.avg_distance or 0)).quantize(Decimal('0.01')),
            avg_trip_duration_minutes=int(result.avg_duration or 0),
            avg_fare_amount=Decimal(str(result.avg_fare or 0)).quantize(Decimal('0.01')),
            total_revenue=Decimal(str(result.total_revenue or 0)).quantize(Decimal('0.01')),
            total_tips=Decimal(str(result.total_tips or 0)).quantize(Decimal('0.01'))
        )
    
    @staticmethod
    def _get_trips_by_hour(query) -> List[TripsByHour]:
        """Obtiene viajes agrupados por hora del día"""
        results = query.with_entities(
            extract('hour', Trip.pickup_datetime).label('hour'),
            func.count(Trip.trip_id).label('count')
        ).group_by(extract('hour', Trip.pickup_datetime)).order_by('hour').all()
        
        return [TripsByHour(hour=int(r.hour) if r.hour else 0, count=r.count) for r in results]
    
    @staticmethod
    def _get_payment_distribution(query) -> List[DistributionByPaymentType]:
        """Obtiene distribución de viajes por tipo de pago"""
        from app.models.payment_type import PaymentType
        
        total = query.count()
        results = query.with_entities(
            PaymentType.payment_type_name,
            func.count(Trip.trip_id).label('count')
        ).outerjoin(PaymentType).group_by(PaymentType.payment_type_name).all()
        
        distribution = []
        for payment_type_name, count in results:
            percentage = Decimal(str((count / total * 100) if total > 0 else 0)).quantize(Decimal('0.01'))
            distribution.append(DistributionByPaymentType(
                payment_type=payment_type_name or "Unknown",
                count=count,
                percentage=percentage
            ))
        
        return distribution
    
    @staticmethod
    def _get_top_zones(query, limit: int = 10) -> List[ZoneStats]:
        """Obtiene las zonas más concurridas"""
        results = query.with_entities(
            Trip.pickup_location_id,
            func.count(Trip.trip_id).label('pickup_count'),
            func.avg(Trip.fare_amount).label('avg_fare')
        ).group_by(Trip.pickup_location_id).order_by(
            desc(func.count(Trip.trip_id))
        ).limit(limit).all()
        
        zones = []
        for location_id, pickup_count, avg_fare in results:
            # Obtener nombre de zona
            zone = query.session.query(TaxiZone).filter(
                TaxiZone.zone_id == location_id
            ).first()
            
            zones.append(ZoneStats(
                zone_id=location_id,
                zone_name=zone.zone_name if zone else f"Zone {location_id}",
                pickup_count=pickup_count,
                dropoff_count=0,
                avg_fare=Decimal(str(avg_fare or 0)).quantize(Decimal('0.01'))
            ))
        
        return zones

# ============ INSTANCIA SINGLETON ============

statistics_service = StatisticsService()

