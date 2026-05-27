from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.statistics_service import statistics_service
from app.core.dependencies import get_current_user
from app.models.user import User
from typing import Optional
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/statistics", tags=["statistics"])

# ============ GENERAR ESTADÍSTICAS (CU13) ============

@router.get("/trips")
async def get_trip_statistics(
    start_date: Optional[datetime] = Query(None),
    end_date: Optional[datetime] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    CU13: Generar estadísticas de viajes
    Genera indicadores y estadísticas del sistema.
    """
    try:
        stats = statistics_service.generate_statistics(db, start_date, end_date)
        
        logger.info(f"Statistics generated for user {current_user.username}")
        
        return {
            "success": True,
            "period_start": stats.period_start,
            "period_end": stats.period_end,
            "kpi": stats.kpi,
            "trips_by_hour": stats.trips_by_hour,
            "payment_distribution": stats.payment_distribution,
            "top_zones": stats.top_zones
        }
    except Exception as e:
        logger.error(f"Error generating statistics: {str(e)}")
        return {
            "success": False,
            "error": str(e)
        }

