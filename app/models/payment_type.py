from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.models.base import Base

class PaymentType(Base):
    __tablename__ = "payment_types"
    
    payment_type_id = Column(Integer, primary_key=True, index=True)
    payment_type_name = Column(String(50), unique=True, nullable=False)
    description = Column(String)
    
    # Relaciones
    trips = relationship("Trip", back_populates="payment_type")
    
    def __repr__(self):
        return f"<PaymentType {self.payment_type_name}>"

