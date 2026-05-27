from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class TaxiZone(Base):
    __tablename__ = "taxi_zones"
    
    zone_id = Column(Integer, primary_key=True, index=True)
    borough = Column(String(100))
    zone_name = Column(String(150))
    service_zone = Column(String(100))
    
    # Relaciones
    pickup_trips = relationship("Trip", foreign_keys="Trip.pickup_location_id",
                               back_populates="pickup_zone")
    dropoff_trips = relationship("Trip", foreign_keys="Trip.dropoff_location_id",
                                back_populates="dropoff_zone")
    
    def __repr__(self):
        return f"<TaxiZone {self.zone_name}>"

