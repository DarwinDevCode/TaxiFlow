from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class TripStatus(Base):
    __tablename__ = "trip_status"
    
    status_id = Column(Integer, primary_key=True, index=True)
    status_name = Column(String(50), unique=True, nullable=False)
    description = Column(String)
    
    # Relaciones
    trips = relationship("Trip", back_populates="status")
    
    def __repr__(self):
        return f"<TripStatus {self.status_name}>"

