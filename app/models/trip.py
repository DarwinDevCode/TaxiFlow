from sqlalchemy import Column, Integer, String, DateTime, Numeric, BigInteger, \
    ForeignKey, func, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from decimal import Decimal
from app.models.base import Base

class Trip(Base):
    __tablename__ = "trips"
    
    trip_id = Column(BigInteger, primary_key=True, index=True)
    vendor_id = Column(Integer, ForeignKey("vendors.vendor_id"), nullable=False, index=True)
    pickup_datetime = Column(DateTime, nullable=False, index=True)
    dropoff_datetime = Column(DateTime, nullable=False, index=True)
    passenger_count = Column(Integer)
    trip_distance = Column(Numeric(10, 2))
    pickup_location_id = Column(Integer, ForeignKey("taxi_zones.zone_id"), 
                                nullable=False, index=True)
    dropoff_location_id = Column(Integer, ForeignKey("taxi_zones.zone_id"), 
                                 nullable=False, index=True)
    rate_code = Column(Integer)
    store_and_fwd_flag = Column(String(1))
    payment_type_id = Column(Integer, ForeignKey("payment_types.payment_type_id"), index=True)
    fare_amount = Column(Numeric(10, 2))
    extra_amount = Column(Numeric(10, 2))
    mta_tax = Column(Numeric(10, 2))
    tip_amount = Column(Numeric(10, 2))
    tolls_amount = Column(Numeric(10, 2))
    improvement_surcharge = Column(Numeric(10, 2))
    congestion_surcharge = Column(Numeric(10, 2))
    airport_fee = Column(Numeric(10, 2))
    total_amount = Column(Numeric(10, 2))
    status_id = Column(Integer, ForeignKey("trip_status.status_id"), 
                       nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relaciones
    vendor = relationship("Vendor", back_populates="trips")
    pickup_zone = relationship("TaxiZone", foreign_keys=[pickup_location_id],
                              back_populates="pickup_trips")
    dropoff_zone = relationship("TaxiZone", foreign_keys=[dropoff_location_id],
                               back_populates="dropoff_trips")
    payment_type = relationship("PaymentType", back_populates="trips")
    status = relationship("TripStatus", back_populates="trips")
    
    @property
    def duration_minutes(self):
        """Calcula duración del viaje en minutos"""
        if self.dropoff_datetime and self.pickup_datetime:
            return int((self.dropoff_datetime - self.pickup_datetime).total_seconds() / 60)
        return None
    
    def __repr__(self):
        return f"<Trip {self.trip_id}>"

